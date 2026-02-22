#include <stdio.h>
#include <stdlib.h>
#include <gccore.h>
#include <wiiuse/wpad.h>

#include <time.h>
#include <math.h>

static void *xfb = NULL;
static GXRModeObj *rmode = NULL;



struct Cell {
	// set by getCell when the coordinates are out of bounds
	bool null;

	int x;
	int y;

	bool flagged;

	bool revealed;
	bool mine;
	int mineNeighbors;
	int flaggedNeighbors;
};

struct Board {
	int width;
	int height;

	int mineCount;

	struct Cell* data;
};

struct State {
	int rumbleTimer;

	bool redraw;

	int cursorX;
	int cursorY;

	int cellsSuccessfullyRevealed;

	struct Board board;
};


float frand() {
	return ((float) rand()) / RAND_MAX;
}


struct Cell NULL_CELL = (struct Cell) {.null = true};

struct Cell* getCell(struct Board* board, int x, int y) {
	if (x < 0 || y < 0 || x >= board->width || y >= board->height)
		return &NULL_CELL;

	return &board->data[y * board->width + x];
	//return board->data + (y * board->width + x) * sizeof(struct Cell);
}

void getNeighbors(struct Board* board, int x, int y, bool includeCenter, struct Cell* result[9]) {
	int i = 0;

	for (int ox = -1; ox <= 1; ox++) {
	for (int oy = -1; oy <= 1; oy++) {
		struct Cell* cell;
		if (!includeCenter && ox == 0 && oy == 0)
			cell = &NULL_CELL;
		else
			cell = getCell(board, x + ox, y + oy);


		result[i] = cell;
		i++;
	}}


}

void clearBoard(struct Board* board) {
	for (int x = 0; x < board->width; x++) {
	for (int y = 0; y < board->height; y++) {
		struct Cell* cell = getCell(board, x, y);


		cell->x = x;
		cell->y = y;

		cell->null = false;
		cell->flagged = false;
		cell->revealed = false;
		cell->mine = false;
		cell->mineNeighbors = 0;
		cell->flaggedNeighbors = 0;
	}}
}

void initBoard(struct Board* board) {
	clearBoard(board);
	for (int i = board->mineCount; i--;) {

		while (true) {
			int x = (int) (frand() * (float) board->width);
			int y = (int) (frand() * (float) board->height);

			// TODO remove later
			if (x == board->width || y == board->height) exit(1);

			struct Cell* cell = getCell(board, x, y);

			if (cell->mine) continue;

			cell->mine = true;
			break;
		}

	}

}

char cellIcon(struct Cell cell) {
	if (cell.flagged) return 'F';
	
	if (!cell.revealed) return '.';

	if (cell.mine) return 'M';

	return " 12345678"[cell.mineNeighbors];
}

// +-+-+-+-+
// | | | | |
// +-+-+-+-+
// | | | | |
// +-+-+-+-+

void drawBoard(struct State state) {
	// NOTE: using either ansi escape codes or format specifiers causes bug
	
	//printf("\x1b[0;0H");
	//printf("\x1b[2J");
	printf("\x1b[H");

	for (int y = 0; y < state.board.height * 2 + 1; y++) {
		for(int x = 0; x < state.board.width * 2 + 1; x++) {


			bool x_odd = x & 1;
			bool y_odd = y & 1;

			bool x_even = !x_odd;
			bool y_even = !y_odd;


			//if (x_even && y_even) {
			//	printf("+");
			//}
			//if(x_odd && y_even) {
			//	printf("-");
			//}
			//if(x_even && y_odd) {
			//	printf("|");
			//}

			if(x_odd && y_odd) {
				int ix = (x - 1) / 2;
				int iy = (y - 1) / 2;

				struct Cell* cell = getCell(&state.board, ix, iy);
				printf("%c", cellIcon(*cell) );

			}
			else if (x == 0 || y == 0 || x == state.board.width * 2 || y == state.board.height * 2 ) {
				printf("#");
			} else {
				printf(" ");
			}



		}
		printf("\n");
	}
	//printf("aaaaaaaaaaaaaaaaaaaaaaaa");


	// top
	printf("\x1b[%i;%iH", state.cursorY*2, state.cursorX*2);
	//printf("\x1b[0;0H");
	printf("+-+");

	// bottom
	printf("\x1b[%i;%iH", state.cursorY*2 + 2, state.cursorX*2);
	//printf("\x1b[2;0H");
	printf("+-+");


	// left
	printf("\x1b[%i;%iH", state.cursorY*2 + 1, state.cursorX*2);
	//printf("\x1b[1;0H");
	printf("|");


	// right
	printf("\x1b[%i;%iH", state.cursorY*2 + 1, state.cursorX*2 + 2);
	//printf("\x1b[1;2H");
	printf("|");
	



	//printf("\x1b[20;0H");
	//printf("flagged = %02hhx", getCell(&state.board, 5, 3)->flagged);




	printf("\x1b[H");

	state.redraw = false;
}



void initCellNumbers(struct Board* board) {
	for(int x = 0; x < board->width; x++) {
	for(int y = 0; y < board->height; y++) {
		
		struct Cell* cell = getCell(board, x, y);
		int mineNeighbors = 0;

		struct Cell* neighbors[9];
		getNeighbors(board, x, y, false, neighbors);

		for (int i = 0; i < 9; i++)
			if (!neighbors[i]->null && neighbors[i]->mine) mineNeighbors++;

		cell->mineNeighbors = mineNeighbors;
	}}

}

void placeMineInTopLeft(struct Board* board, int blacklistCenterX, int blacklistCenterY) {
	for (int x = 0; x < board->width; x++) {
	for (int y = 0; y < board->height; y++) {

		if (abs(x - blacklistCenterX) <= 1 && abs(y - blacklistCenterY) <= 1) continue;

		struct Cell* cell = getCell(board, x, y);
		if (cell->mine) continue;

		cell->mine = true;
		return;

	}}
}

void firstClick(struct Board* board, int x, int y) {
	// clear the area that the user clicked
	// by moving the mines to the top left



	struct Cell* neighbors[9];
	getNeighbors(board, x, y, true, neighbors);

	for (int i = 0; i < 9; i++) {
		struct Cell* cell = neighbors[i];
		if (cell->null) continue;

		if (cell->mine) {
			cell->mine = false;

			placeMineInTopLeft(board, cell->x, cell->y);
		}
	}

	initCellNumbers(board);
}

void lose(struct State* state) {
	for (int x = 0; x < state->board.width; x++) {
	for (int y = 0; y < state->board.height; y++) {

		getCell(&state->board, x, y)->revealed = true;


	}}

	state->redraw = true;

	WPAD_Rumble(0, 1);
	state->rumbleTimer = 50;

}


void win(struct State* state) {
	printf("\x1b[25;0H");
	printf("You win");

	state->redraw = true;
}

void revealCell(struct State* state, int x, int y) {
	struct Cell* cell = getCell(&state->board, x, y);

	if (cell->revealed) return;
	if (cell->flagged) return;


	if (cell->mine) {
		lose(state);
		return;
	}

	state->cellsSuccessfullyRevealed++;

	cell->revealed = true;

	if (cell->mineNeighbors > 0) return;

	struct Cell* neighbors[9];
	getNeighbors(&state->board, x, y, false, neighbors);

	for(int i = 0; i < 9; i++) {
		struct Cell* neighbor = neighbors[i];
		if(!neighbor->null) revealCell(state, neighbor->x, neighbor->y);
	}
}


//---------------------------------------------------------------------------------
int main(int argc, char **argv) {
//---------------------------------------------------------------------------------

	// Initialise the video system
	VIDEO_Init();

	// This function initialises the attached controllers
	WPAD_Init();

	// Obtain the preferred video mode from the system
	// This will correspond to the settings in the Wii menu
	rmode = VIDEO_GetPreferredMode(NULL);

	// Allocate memory for the display in the uncached region
	xfb = MEM_K0_TO_K1(SYS_AllocateFramebuffer(rmode));

	// Initialise the console, required for printf
	console_init(xfb,20,20,rmode->fbWidth,rmode->xfbHeight,rmode->fbWidth*VI_DISPLAY_PIX_SZ);
	//SYS_STDIO_Report(true);

	// Set up the video registers with the chosen mode
	VIDEO_Configure(rmode);

	// Tell the video hardware where our display memory is
	VIDEO_SetNextFramebuffer(xfb);

	// Make the display visible
	VIDEO_SetBlack(false);

	// Flush the video register changes to the hardware
	VIDEO_Flush();

	// Wait for Video setup to complete
	VIDEO_WaitVSync();
	if(rmode->viTVMode&VI_NON_INTERLACE) VIDEO_WaitVSync();



	srand(time(NULL));

	//int width = 9;
	//int height = 9;

	//int mineCount = 10;

	int width = 20;
	int height = 12;

	int mineCount = 50;



	struct Cell cellData[width * height];

	struct State state = {
		.rumbleTimer = -1,

		.redraw = false,

		.cursorX = 0,
		.cursorY = 0,

		.cellsSuccessfullyRevealed = 0,

		.board = {
			.width = width,
			.height = height,
			.mineCount = mineCount,

			.data = cellData
		}
	};



	initBoard(&state.board);


	drawBoard(state);
	//printf("%02hhx", getCell(&state.board, 5, 3)->flagged);

	bool isFirstClick = true;
	while(1) {

		if (state.rumbleTimer > 0)
			state.rumbleTimer--;
		else if (state.rumbleTimer == 0) {
			WPAD_Rumble(0, 0);
			state.rumbleTimer = -1;
		}

		// Call WPAD_ScanPads each loop, this reads the latest controller states
		WPAD_ScanPads();

		// WPAD_ButtonsDown tells us which buttons were pressed in this loop
		// this is a "one shot" state which will not fire again until the button has been released
		u32 pressed = WPAD_ButtonsDown(0);
		u32 unpressed = WPAD_ButtonsUp(0);


		// left
		if (pressed & WPAD_BUTTON_UP) { state.cursorX--; state.redraw = true; }

		// right
		if (pressed & WPAD_BUTTON_DOWN) { state.cursorX++; state.redraw = true; }

		// up
		if (pressed & WPAD_BUTTON_RIGHT) { state.cursorY--; state.redraw = true; }

		// down
		if (pressed & WPAD_BUTTON_LEFT) { state.cursorY++; state.redraw = true; }

		if (state.cursorX < 0) state.cursorX = state.board.width-1;
		if (state.cursorX >= state.board.width) state.cursorX = 0;

		if (state.cursorY < 0) state.cursorY = state.board.height-1;
		if (state.cursorY >= state.board.height) state.cursorY = 0;



		struct Cell* cell = getCell(&state.board, state.cursorX, state.cursorY);
		struct Cell* neighbors[9];

		if (pressed & WPAD_BUTTON_1 && !cell->revealed) {
			cell->flagged = !cell->flagged;

			getNeighbors(&state.board, state.cursorX, state.cursorY, false, neighbors);

			for (int i = 0; i < 9; i++) {
				neighbors[i]->flaggedNeighbors += cell->flagged ? 1 : -1;
			}

			state.redraw = true;
		}

		if (pressed & WPAD_BUTTON_2) {
			if (isFirstClick && !cell->flagged) {
				isFirstClick = false;
				firstClick(&state.board, state.cursorX, state.cursorY);

				getNeighbors(&state.board, state.cursorX, state.cursorY, true, neighbors);

				for (int i = 0; i < 9; i++) {
					struct Cell* cell = neighbors[i];
					if (!cell->null) revealCell(&state, cell->x, cell->y);
				}
			} else
				revealCell(&state, state.cursorX, state.cursorY);

			if (state.cellsSuccessfullyRevealed == state.board.width * state.board.height - state.board.mineCount) {
				win(&state);
			}

			state.redraw = true;
		}

		if (state.redraw) drawBoard(state);



		// We return to the launcher application via exit
		if ( pressed & WPAD_BUTTON_HOME ) exit(0);

		// Wait for the next frame
		VIDEO_WaitVSync();
	}

	return 0;
}
