#include <math.h>

#include <GLFW/glfw3.h>

#include "cam.h"
#include "player.h"
#include "math/linalg.h"
#include "math/util.h"
#include "state.h"

// TODO: no need to specifically declare basis vectors. could just start with an identity matrix
// TODO: make order of transformations more clear
void Cam_makeView(struct Mat4* out, struct Cam cam) {
	struct Vec4 right   = {1.0f /*/ cam.scale*/, 0.0f,              0.0f,             1.0f};
	struct Vec4 up      = {0.0f,             1.0f /*/ cam.scale*/,  0.0f,             1.0f};
	struct Vec4 forward = {0.0f,             0.0f,             1.0f /*/ cam.scale*/, 1.0f};

	// inverse of cam yaw
	struct Mat4 yawMat;
	Mat4_makeRotationXZ(&yawMat, -cam.yaw);

	struct Mat4 pitchMat;
	Mat4_makeRotationZY(&pitchMat, -cam.pitch);

	Vec4_transform(&right, yawMat, right);
	Vec4_transform(&up, yawMat, up);
	Vec4_transform(&forward, yawMat, forward);

	Vec4_transform(&right, pitchMat, right);
	Vec4_transform(&up, pitchMat, up);
	Vec4_transform(&forward, pitchMat, forward);

	// inverse of cam rotations
	struct Mat4 rotationMat;
	Mat4_makeEmpty(&rotationMat);

	rotationMat.m[0][0] = right.x;   rotationMat.m[0][1] = right.y;   rotationMat.m[0][2] = right.z;
	rotationMat.m[1][0] = up.x;      rotationMat.m[1][1] = up.y;      rotationMat.m[1][2] = up.z;
	rotationMat.m[2][0] = forward.x; rotationMat.m[2][1] = forward.y; rotationMat.m[2][2] = forward.z;

	// lol
	rotationMat.m[3][3] = 1.0f;

	// inverse of cam pos
	struct Mat4 translationMat;
	Mat4_makeTranslation(&translationMat, -cam.pos.x, -cam.pos.y, -cam.pos.z);

	// (A * B)^-1 = B^-1 * A^-1
	// do inverse translation, then inverse rotation
	Mat4_compose(out, &rotationMat, &translationMat);
}

void Cam_syncWithPlayer(struct Cam* cam, struct Player player) {
	//Vec4_copy(*(cam->pos), player.pos);
	Vec4_copy(&cam->pos, player.pos);

	cam->yaw = player.yaw;
	cam->pitch = player.pitch;
}

void Cam_lerpToPlayer(struct Cam* cam, struct Player player, float speed) {
	float elapsedSinceLastTick = glfwGetTime() - g_gameState.lastTickTime;
	
	float t = elapsedSinceLastTick * (float)g_gameState.ticksPerSecond * speed;
	t = fmin(t, 1.0f);

	cam->pos.x = lerp(player.previousPos.x, player.pos.x, t);
	cam->pos.y = lerp(player.previousPos.y, player.pos.y, t);
	cam->pos.z = lerp(player.previousPos.z, player.pos.z, t);

	cam->yaw = player.yaw;
	cam->pitch = player.pitch;
}

void Cam_updateFOV(struct Cam* cam) {
	cam->fov -= g_gameState.mouse.scrollDeltaY/25.0f;


	const float safety = 0.1f;
	cam->fov = clamp(cam->fov, 0.0f + safety, M_PI - safety);

	g_gameState.mouse.scrollDeltaX = 0.0f;
	g_gameState.mouse.scrollDeltaY = 0.0f;
}
