#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <math.h>

#include <glad/glad.h>
#include <GLFW/glfw3.h>

#include "shader.h"
#include "linalg.h"


// float cubeData[]
#include "cube.c"

int g_width = 500;
int g_height = 500;

void resize_cb(GLFWwindow* window, int width, int height) {
	g_width = width;
	g_height = height;

	glViewport(0, 0, width, height);
}

void fail(char* msg) {
	fputs(msg, stderr);
	glfwTerminate();
	exit(1);
}

int main() {
	printf("Yo!\n");

	glfwInit();
	glfwWindowHint(GLFW_CONTEXT_VERSION_MAJOR, 3);
	glfwWindowHint(GLFW_CONTEXT_VERSION_MINOR, 3);
	glfwWindowHint(GLFW_OPENGL_PROFILE, GLFW_OPENGL_CORE_PROFILE);

	GLFWwindow* window = glfwCreateWindow(g_width, g_height, "Procedural Textures", NULL, NULL);

	if (window == NULL) {
		fail("Failed to create window.\n");
	}

	glfwMakeContextCurrent(window);
	glfwSetFramebufferSizeCallback(window, resize_cb);

	//glfwSetCursorPosCallback(window, );
	//glfwSetScrollCallback(window, );
	//glfwSetInputMode(window, GLFW_CURSOR, GLFW_CURSOR_DISABLED);

	if (!gladLoadGLLoader((GLADloadproc) glfwGetProcAddress)) {
		fail("GLAD fail\n");
	}

	glViewport(0, 0, g_width, g_height);


	GLuint VBO;

	glGenBuffers(1, &VBO);
	glBindBuffer(GL_ARRAY_BUFFER, VBO);
	glBufferData(GL_ARRAY_BUFFER, sizeof(cubeData), cubeData, GL_STATIC_DRAW);

	GLuint VAO;
	glGenVertexArrays(1, &VAO);

	glBindVertexArray(VAO);
		glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, sizeof(float) * 8, (void*) 0);
		glEnableVertexAttribArray(0);

		glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, sizeof(float) * 8, (void*) (sizeof(float) * 3));
		glEnableVertexAttribArray(1);

		glVertexAttribPointer(2, 2, GL_FLOAT, GL_FALSE, sizeof(float) * 8, (void*) (sizeof(float) * 6));
		glEnableVertexAttribArray(2);

	// unbind
	glBindVertexArray(0);
	glBindBuffer(GL_ARRAY_BUFFER, 0);


	GLuint shaderProgram = createShaderProgram("cube.vert", "cube.frag");
	
	GLint modelLoc = glGetUniformLocation(shaderProgram, "model");
	GLint viewLoc = glGetUniformLocation(shaderProgram, "view");
	GLint projLoc = glGetUniformLocation(shaderProgram, "projection");

	GLint timeLoc = glGetUniformLocation(shaderProgram, "time");


	glEnable(GL_DEPTH_TEST);


	glUseProgram(shaderProgram);
	glBindVertexArray(VAO);

	while(!glfwWindowShouldClose(window)) {
		if (glfwGetKey(window, GLFW_KEY_Q) == GLFW_PRESS) {
			glfwSetWindowShouldClose(window, true);
		}

		float time = glfwGetTime();

		Mat4 modelMat = Mat4_newRotationY(time);
		//Mat4_translate(&modelMat, cosf(time/5.0f)*5.0f, sinf(time)*2.0f, -3.5f);
		Mat4_translate(&modelMat, cosf(time)*2.0f, sinf(time)*2.0f, -3.5f);

		Mat4 viewMat = Mat4_newIdentity();
		Mat4 projMat = Mat4_newPerspective(100.0f * M_PI / 180.0f, (float)g_width / (float)g_height, 0.1f, 100.0f);

		glClearColor(0.1f, 0.1f, 0.1f, 1.0f);
		glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT);


		glUniformMatrix4fv(modelLoc, 1, GL_FALSE, (float*)modelMat.m);
		glUniformMatrix4fv(viewLoc, 1, GL_FALSE, (float*)viewMat.m);
		glUniformMatrix4fv(projLoc, 1, GL_FALSE, (float*)projMat.m);

		glUniform1f(timeLoc, time);

		glDrawArrays(GL_TRIANGLES, 0, 36);


		glfwSwapBuffers(window);
		glfwPollEvents();
	}

	glfwTerminate();
	return 0;
}

