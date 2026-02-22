#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>

#include <glad/glad.h>
#include <GLFW/glfw3.h>

#include "shader.h"

/*bool getShaderType(char* filename, GLenum* type) {
	char* dot = strrchr(filename, '.');

	if (dot) {
		if (strcmp(dot, ".frag") == 0) {
			*type = GL_FRAGMENT_SHADER;
		}

		if (strcmp(dot, ".vert") == 0) {
			*type = GL_VERTEX_SHADER;
		}
		return true;
	}

	return false;
}*/

void activateTexture(struct Texture texture) {
	glActiveTexture(GL_TEXTURE0 + texture.unit);
	glBindTexture(GL_TEXTURE_2D, texture.texture);
}

struct MaterialLocation shaderGetMaterialLocation(GLuint shaderProgram, char* name) {
	int nameLen = strlen(name);

	//char ambientAccess   [nameLen + strlen(".ambient")   + 1];// = {0};
	char diffuseAccess   [nameLen + strlen(".diffuseSampler")   + 1];// = {0};
	char specularAccess  [nameLen + strlen(".specularSampler")  + 1];// = {0};
	char shininessAccess [nameLen + strlen(".shininess") + 1];// = {0};

	//                                                + nullbyte
	//snprintf(ambientAccess,   sizeof(ambientAccess)   + sizeof(char), "%s%s", name, ".ambient");
	snprintf(diffuseAccess,   sizeof(diffuseAccess)   + sizeof(char), "%s%s", name, ".diffuseSampler");
	snprintf(specularAccess,  sizeof(specularAccess)  + sizeof(char), "%s%s", name, ".specularSampler");
	snprintf(shininessAccess, sizeof(shininessAccess) + sizeof(char), "%s%s", name, ".shininess");

	//printf("ambientAccess: %s\n", ambientAccess);

	struct MaterialLocation materialLocation = {
		//.ambientLocation   = glGetUniformLocation(shaderProgram, ambientAccess),
		//.diffuseLocation   = glGetUniformLocation(shaderProgram, diffuseAccess),
		.diffuseSamplerLocation   = glGetUniformLocation(shaderProgram, diffuseAccess),

		.specularSamplerLocation  = glGetUniformLocation(shaderProgram, specularAccess),
		.shininessLocation = glGetUniformLocation(shaderProgram, shininessAccess)
	};

	return materialLocation;
}

void shaderSendMaterialSamplers(struct MaterialLocation materialLocation, struct Material material) {
	glUniform1i(materialLocation.diffuseSamplerLocation, material.diffuseTexture.unit);
	glUniform1i(materialLocation.specularSamplerLocation, material.specularTexture.unit);
}

void shaderSendMaterial(struct MaterialLocation materialLocation, struct Material material) {
	//glUniform3f(materialLocation.ambientLocation, material.ambient.x, material.ambient.y, material.ambient.z);
	//glUniform3f(materialLocation.diffuseLocation, material.diffuse.x, material.diffuse.y, material.diffuse.z);
	//glUniform1i(materialLocation.diffuseSamplerLocation, material.diffuseSampler);
	//glUniform3f(materialLocation.specularLocation, material.specular.x, material.specular.y, material.specular.z);

	glUniform1f(materialLocation.shininessLocation, material.shininess);
}

struct LightLocation shaderGetLightLocation(GLuint shaderProgram, char* name) {
	int nameLen = strlen(name);

	char posAccess       [nameLen + strlen(".pos")       + 1];
	char ambientAccess   [nameLen + strlen(".ambient")   + 1];// = {0};
	char diffuseAccess   [nameLen + strlen(".diffuse")   + 1];// = {0};
	char specularAccess  [nameLen + strlen(".specular")  + 1];// = {0};

	//                                                + nullbyte
	snprintf(posAccess,       sizeof(posAccess)       + sizeof(char), "%s%s", name, ".pos");
	snprintf(ambientAccess,   sizeof(ambientAccess)   + sizeof(char), "%s%s", name, ".ambient");
	snprintf(diffuseAccess,   sizeof(diffuseAccess)   + sizeof(char), "%s%s", name, ".diffuse");
	snprintf(specularAccess,  sizeof(specularAccess)  + sizeof(char), "%s%s", name, ".specular");

	printf("posAccess: %s\n", posAccess);

	struct LightLocation lightLocation = {
		.posLocation       = glGetUniformLocation(shaderProgram, posAccess),
		.ambientLocation   = glGetUniformLocation(shaderProgram, ambientAccess),
		.diffuseLocation   = glGetUniformLocation(shaderProgram, diffuseAccess),
		.specularLocation  = glGetUniformLocation(shaderProgram, specularAccess)
	};

	return lightLocation;
}

void shaderSendLight(struct LightLocation lightLocation, struct Light light) {
	glUniform3f(lightLocation.posLocation, light.pos.x, light.pos.y, light.pos.z);

	glUniform3f(lightLocation.ambientLocation, light.ambient.x, light.ambient.y, light.ambient.z);
	glUniform3f(lightLocation.diffuseLocation, light.diffuse.x, light.diffuse.y, light.diffuse.z);
	glUniform3f(lightLocation.specularLocation, light.specular.x, light.specular.y, light.specular.z);
}

enum FailureType {
	SHADER,
	PROGRAM
};

static void logAndExit(unsigned int id, enum FailureType type, char* shaderPath_1, char* shaderPath_2) {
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
	exit(1);
}

unsigned int compileShader(char* path, GLenum type) {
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

	unsigned int shader = glCreateShader(type);
	if (!shader) {
		fprintf(stderr, "Failed to create shader");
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
	unsigned int shaderProgram = glCreateProgram();

	unsigned int vs = compileShader(vsPath, GL_VERTEX_SHADER);
	unsigned int fs = compileShader(fsPath, GL_FRAGMENT_SHADER);

	glAttachShader(shaderProgram, vs);
	glAttachShader(shaderProgram, fs);

	glLinkProgram(shaderProgram);

	int success;
	glGetProgramiv(shaderProgram, GL_LINK_STATUS, &success);
	if (!success) {
		logAndExit(shaderProgram, PROGRAM, vsPath, fsPath);
	}

	glDeleteShader(vs);
	glDeleteShader(fs);

	return shaderProgram;
}

/*
unsigned int createShaderProgram(int shaderCount, char* shaderPaths[],
		int infoLogLength, char* shaderInfoLogs[], char programInfoLog[])
{

	unsigned int shaderProgram = glCreateProgram();
	if (!shaderProgram) { return 0; }

	unsigned int ret = shaderProgram;


	unsigned int createdShaders[shaderCount];
	bool shaderFailures[shaderCount];

	// File failed to open, didn't have a valid extension, or allocation failed
	bool fileFailed = false;

	// Shader failed to compile
	bool shaderFailed = false;

	for (int i = 0; i < shaderCount; i++) {
		char* filename = shaderPaths[i];


		GLenum shaderType;
		// TODO handle failure here
		if (!getShaderType(filename, &shaderType)) {
			fileFailed = true;
			shaderFailures[i] = false;
			break;
		}


		// TODO handle failure here
		FILE* f = fopen(filename, "r");

		if (!f) {
			fileFailed = true;
			shaderFailures[i] = false;
			break;
		}


		fseek(f, 0, SEEK_END);
		long len = ftell(f);
		fseek(f, 0, SEEK_SET);


		char* text = malloc(len + 1);

		if (!text) {
			fileFailed = true;
			shaderFailures[i] = false;

			fclose(f);
			break;
		}

		fread(text, 1, len, f);

		text[len] = '\0';

		const char* shaderSource = text;


			unsigned int shader = glCreateShader(shaderType);
			createdShaders[i] = shader;

			glShaderSource(shader, 1, &shaderSource, NULL);
			glCompileShader(shader);
			
				int success;
				glGetShaderiv(shader, GL_COMPILE_STATUS, &success);

				if (!success) {
					shaderFailed = true;
					shaderFailures[i] = true;
					if (shaderInfoLogs) {
						glGetShaderInfoLog(shader, infoLogLength, NULL, shaderInfoLogs[i]);
					}

					free(text);
					fclose(f);
					continue;
				}

				shaderFailures[i] = false;
			glAttachShader(shaderProgram, shader);


		free(text);
		fclose(f);

		//printf("The file %s is %d long\n", shaderPaths[i], len);
	}

	if (shaderFailed || fileFailed) {
		glDeleteProgram(shaderProgram);
		ret = 0;
	}

	if (!shaderFailed && !fileFailed) {
		glLinkProgram(shaderProgram);

		int success;
		glGetProgramiv(shaderProgram, GL_LINK_STATUS, &success);
		if (!success && programInfoLog) {
			glGetProgramInfoLog(shaderProgram, infoLogLength, NULL, programInfoLog);
		}
	}

	for (int i = 0; i < shaderCount; i++) {
		if (shaderFailures[i]) {
			glDeleteShader(createdShaders[i]);
		}
	}

	return ret;
}
*/
