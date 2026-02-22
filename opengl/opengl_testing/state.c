#include "state.h"

struct GameState g_gameState = {
	.window = {
		.width = 500,
		.height = 500
	},

	.mouse = {
		.x = 0,
		.y = 0,

		.deltaX = 0,
		.deltaY = 0,
		.beforeFirstUpdate = true,

		.scrollDeltaX = 0.0f,
		.scrollDeltaY = 0.0f
	},
	
	.moveCommand = {
		.moveForward = false,
		.moveLeft = false,
		.moveBackward = false,
		.moveRight = false,

		.moveUp = false,
		.moveDown = false
	},

	.ticksPerSecond = 32,
	.lastTickTime = 0.0f
};

/*void resetMouseDelta() {
	g_gameState.mouse.deltaX = 0.0f;
	g_gameState.mouse.deltaY = 0.0f;
}*/

