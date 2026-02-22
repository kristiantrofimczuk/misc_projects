#include <stdio.h>
#include <stdlib.h>
#include <assert.h>

#include <glad/glad.h>
#include <GLFW/glfw3.h>

enum FailureType {
	SHADER,
	PROGRAM
};

static void logAndExit(GLuint id, enum FailureType type, char* shaderPath_1, char* shaderPath_2) {
	assert((type == SHADER && shaderPath_1 && !shaderPath_2) || (type == PROGRAM && shaderPath_1 && shaderPath_2));

	char* logText;

	GLint logLen;

	// https://registry.khronos.org/OpenGL-Refpages/es2.0/xhtml/glGetShaderiv.xml
	// "including the null termination character"
	if (type == SHADER) {
		glGetShaderiv(id, GL_INFO_LOG_LENGTH, &logLen);
	}
	if (type == PROGRAM) {
		glGetProgramiv(id, GL_INFO_LOG_LENGTH, &logLen);
	}

	logText = malloc(logLen);
	logText[logLen - 1] = '\0';

	if (type == SHADER) {
		glGetShaderInfoLog(id, logLen, NULL, logText);

		fprintf(stderr, "Error compiling shader at `%s`. Info log:\n%s", shaderPath_1, logText);
	}
	if (type == PROGRAM) {
		glGetProgramInfoLog(id, logLen, NULL, logText);

		fprintf(stderr, "Error linking shader pair (`%s`, `%s`). Info log:\n%s", shaderPath_1, shaderPath_2, logText);
	}

	free(logText);

	glfwTerminate();
	exit(1);
}

GLuint compileShader(char* path, GLenum type) {
	FILE* f = fopen(path, "r");
	if (!f) {
		fprintf(stderr, "Failed to load shader at path %s\n", path);
		exit(1);
	}

	fseek(f, 0, SEEK_END);
	long len = ftell(f);
	fseek(f, 0, SEEK_SET);

	char* text = malloc(len + 1);

	if (!text) {
		fprintf(stderr, "Failed to allocate memory for shader source\n");
		exit(1);
	}

	fread(text, 1, len, f);

	text[len] = '\0';

	GLuint shader = glCreateShader(type);
	if (!shader) {
		fprintf(stderr, "Failed to create shader\n");
		exit(1);
	}

	const char* shaderSource = text;
	glShaderSource(shader, 1, &shaderSource, NULL);

	free(text);

	glCompileShader(shader);

	int success;
	glGetShaderiv(shader, GL_COMPILE_STATUS, &success);
	if (!success) {
		logAndExit(shader, SHADER, path, NULL);
	}

	return shader;
}

unsigned int createShaderProgram(char* vsPath, char* fsPath) {
	GLuint shaderProgram = glCreateProgram();

	GLuint vs = compileShader(vsPath, GL_VERTEX_SHADER);
	GLuint fs = compileShader(fsPath, GL_FRAGMENT_SHADER);

	glAttachShader(shaderProgram, vs);
	glAttachShader(shaderProgram, fs);

	glLinkProgram(shaderProgram);

	GLint success;
	glGetProgramiv(shaderProgram, GL_LINK_STATUS, &success);
	if (!success) {
		logAndExit(shaderProgram, PROGRAM, vsPath, fsPath);
	}

	glDeleteShader(vs);
	glDeleteShader(fs);

	return shaderProgram;
}

