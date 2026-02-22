#include "player.h"
#include "math/linalg.h"
#include "input.h"
#include "state.h"

void Player_updatePosition(struct Player* player) {
	struct Vec4 right = {1.0f, 0.0f, 0.0f, 1.0f};
	struct Vec4 forward = {0.0f, 0.0f, -1.0f, 1.0f};

	struct Mat4 yawMat;
	Mat4_makeRotationXZ(&yawMat, player->yaw);

	Vec4_transform(&right, yawMat, right);
	Vec4_transform(&forward, yawMat, forward);

	struct Vec4 movement = {0.0f, 0.0f, 0.0f, 1.0f};
	if (g_gameState.moveCommand.moveForward) {
		movement.x += forward.x; 
		movement.y += forward.y;
		movement.z += forward.z;
	}

	if (g_gameState.moveCommand.moveLeft) {
		movement.x += -right.x; 
		movement.y += -right.y;
		movement.z += -right.z;
	}

	if (g_gameState.moveCommand.moveBackward) {
		movement.x += -forward.x; 
		movement.y += -forward.y;
		movement.z += -forward.z;
	}

	if (g_gameState.moveCommand.moveRight) {
		movement.x += right.x; 
		movement.y += right.y;
		movement.z += right.z;
	}


	if (g_gameState.moveCommand.moveUp) {
		movement.y += 1.0f;
	}

	if (g_gameState.moveCommand.moveDown) {
		movement.y -= 1.0f;
	}

	Vec4_copy(&player->previousPos, player->pos);

	// TODO: normalize movement
	player->pos.x += movement.x/3.0f;
	player->pos.y += movement.y/3.0f;
	player->pos.z += movement.z/3.0f;

	resetMoveCommand();
}

void Player_updateRotation(struct Player* player) {
	player->yaw += g_gameState.mouse.deltaX / 250.0f;
	player->pitch += g_gameState.mouse.deltaY / 250.0f;

	g_gameState.mouse.deltaX = 0.0f;
	g_gameState.mouse.deltaY = 0.0f;
}
