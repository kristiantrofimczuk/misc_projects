#ifndef PLAYER_H
#define PLAYER_H

#include "math/linalg.h"

struct Player {
	struct Vec4 pos;
	struct Vec4 previousPos;

	float yaw;
	float pitch;
};


void Player_updatePosition(struct Player* player);

void Player_updateRotation(struct Player* player);

#endif
