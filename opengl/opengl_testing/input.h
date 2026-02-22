#ifndef INPUT_H
#define INPUT_H

#include <stdbool.h>

#include <GLFW/glfw3.h>

struct MoveCommand {
	bool moveForward;
	bool moveLeft;
	bool moveBackward;
	bool moveRight;

	bool moveUp;
	bool moveDown;
};

void resetMoveCommand();

void processInput(GLFWwindow* window);

void mousePos_cb(GLFWwindow* window, double x, double y);
void mouseScroll_cb(GLFWwindow* window, double dx, double dy);

#endif
