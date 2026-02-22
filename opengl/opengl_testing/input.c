//#include <stdio.h>
#include <stdbool.h>

#include <GLFW/glfw3.h>

#include "state.h"

void resetMoveCommand() {
	g_gameState.moveCommand.moveForward = false;
	g_gameState.moveCommand.moveLeft = false;
	g_gameState.moveCommand.moveBackward = false;
	g_gameState.moveCommand.moveRight = false;

	g_gameState.moveCommand.moveUp = false;
	g_gameState.moveCommand.moveDown = false;
}

void processInput(GLFWwindow* window) {
	if (glfwGetKey(window, GLFW_KEY_ESCAPE) == GLFW_PRESS) {
		glfwSetWindowShouldClose(window, true);
	}

	if (glfwGetKey(window, GLFW_KEY_W) == GLFW_PRESS) {
		g_gameState.moveCommand.moveForward = true;
	}

	if (glfwGetKey(window, GLFW_KEY_A) == GLFW_PRESS) {
		g_gameState.moveCommand.moveLeft = true;
	}

	if (glfwGetKey(window, GLFW_KEY_S) == GLFW_PRESS) {
		g_gameState.moveCommand.moveBackward = true;
	}

	if (glfwGetKey(window, GLFW_KEY_D) == GLFW_PRESS) {
		g_gameState.moveCommand.moveRight = true;
	}


	if (glfwGetKey(window, GLFW_KEY_SPACE) == GLFW_PRESS) {
		g_gameState.moveCommand.moveUp = true;
	}

	if (glfwGetKey(window, GLFW_KEY_LEFT_SHIFT) == GLFW_PRESS) {
		g_gameState.moveCommand.moveDown = true;
	}
}

void mousePos_cb(GLFWwindow* window, double x, double y) {
	if (g_gameState.mouse.beforeFirstUpdate) {
		g_gameState.mouse.x = (float)x;
		g_gameState.mouse.y = (float)y;

		//g_gameState.mouse.deltaX = 0.0f;
		//g_gameState.mouse.deltaY = 0.0f;

		g_gameState.mouse.beforeFirstUpdate = false;

		return;
	}

	g_gameState.mouse.deltaX = ((float)x) - g_gameState.mouse.x;
	g_gameState.mouse.deltaY = ((float)y) - g_gameState.mouse.y;

	g_gameState.mouse.x = (float)x;
	g_gameState.mouse.y = (float)y;
}

void mouseScroll_cb(GLFWwindow* window, double dx, double dy) {
	g_gameState.mouse.scrollDeltaX = (float)dx;
	g_gameState.mouse.scrollDeltaY = (float)dy;

	//printf("lol: %lf\n", dy);
}

