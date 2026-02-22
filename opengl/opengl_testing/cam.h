#ifndef CAM_H
#define CAM_H

#include "math/linalg.h"
#include "player.h"

struct Cam {
	struct Vec4 pos;
	
	float yaw;
	float pitch;

	float scale;

	float fov;

	float znear;
	float zfar;

	//struct Vec4 right;
	//struct Vec4 up;
	//struct Vec4 forward;
};

void Cam_makeView(struct Mat4* out, struct Cam cam);

//void Cam_updateRotation(struct Cam* cam);
void Cam_syncWithPlayer(struct Cam* cam, struct Player player);
void Cam_lerpToPlayer(struct Cam* cam, struct Player player, float speed);

void Cam_updateFOV(struct Cam* cam);

#endif
