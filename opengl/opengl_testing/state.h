#ifndef STATE_H
#define STATE_H

#include <stdbool.h>

#include "cam.h"
#include "input.h"

struct Mouse {
	float x;
	float y;
	
	float deltaX;
	float deltaY;
	bool beforeFirstUpdate;

	float scrollDeltaX;
	float scrollDeltaY;
};

struct Window {
	int width;
	int height;
};

struct GameState {
	struct Window window;
	struct Mouse mouse;

	struct MoveCommand moveCommand;
	int ticksPerSecond;
	float lastTickTime;

	//struct Cam camera;
};

extern struct GameState g_gameState;


//void resetMouseDelta();

#endif
