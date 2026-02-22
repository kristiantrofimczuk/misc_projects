
#include <GLFW/glfw3.h>

#include "player.h"
#include "state.h"

void tick(struct Player* player) {
	Player_updatePosition(player);

	g_gameState.lastTickTime = glfwGetTime();
}

