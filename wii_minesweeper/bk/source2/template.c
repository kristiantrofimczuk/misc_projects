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
};

struct Board {
	int width;
	int height;

	struct Cell* data;
};

struct State {
	int cursorX;
	int cursorY;

	bool redraw;

	struct Board board;
};


int cursorX = 0;
int cursorY = 0;

float frand() {
	return ((float) rand()) / RAND_MAX;
}


struct Cell NULL_CELL = (struct Cell) {.null = true};

struct Cell* getCell(struct Board* board, int x, int y) {
	if (x < 0 || y < 0 || x >= board->width || y >= board->height)
		return &NULL_CELL;

	//return &board->data[y * board->width + x];
	return board->data + (y * board->width + x) * sizeof(struct Cell);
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
	for (int x = 0; x < board->width; x++) { for(int y = 0; y < board->height; y++) {
		struct Cell* cell = getCell(board, x, y);


		cell->x = x;
		cell->y = y;

		cell->null = false;
		cell->flagged = false;
		cell->revealed = false;
		cell->mine = false;
		cell->mineNeighbors = 0;
	}}
}

void initBoard(struct Board* board) {
	clearBoard(board);
	for (int i = 10; i--;) {

		while (true) {
			int x = (int) (frand() * 8.0f);
			int y = (int) (frand() * 8.0f);

			struct Cell* cell = getCell(board, x, y);

			if (cell->mine) continue;

			cell->mine = true;
			break;
		}

	}

}

char cellIcon(struct Cell cell) {
	if (cell.flagged) return 'F';
	
	if (!cell.revealed) return '?';

	if (cell.mine) return 'M';

	return " 12345678"[cell.mineNeighbors];
}

// +-+-+-+-+
// | | | | |
// +-+-+-+-+
// | | | | |
// +-+-+-+-+

void drawBoard(struct Board board) {
	//printf("\x1b[0;0H");
	printf("\x1b[2J");
	printf("\x1b[H");

	for (int y = 0; y < board.height * 2 + 1; y++) {
		for(int x = 0; x < board.width * 2 + 1; x++) {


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

				struct Cell* cell = getCell(&board, ix, iy);
				printf("%c", cellIcon(*cell) );

			}
			else if (x == 0 || y == 0 || x == board.width * 2 || y == board.height * 2 ) {
				printf("#");
			} else {
				printf(" ");
			}



		}
		printf("\n");
	}


	// top
	printf("\x1b[%i;%iH",cursorY*2, cursorX*2);
	printf("+-+");

	// bottom
	printf("\x1b[%i;%iH",cursorY*2 + 2, cursorX*2);
	printf("+-+");


	// left
	printf("\x1b[%i;%iH",cursorY*2 + 1, cursorX*2);
	printf("|");


	// right
	printf("\x1b[%i;%iH",cursorY*2 + 1, cursorX*2 + 2);
	printf("|");
	
	printf("\x1b[H");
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

		//for (int ox = -1; ox <= 1; ox++) {
		//for (int oy = -1; oy <= 1; oy++) {
		//	if (ox == 0 && oy == 0) continue;

		//	struct Cell* neighbor = getCell(board, x + ox, y + oy);

		//	if (neighbor->mine) mineNeighbors++;

		//}}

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

	//for (int ox = -1; ox <= 1; ox++) {
	//for (int oy = -1; oy <= 1; oy++) {

	//	struct Cell* cell = getCell(board, x + ox, y + oy);
	//	cell->mine = false;

	//	placeMineInTopLeft(board, x, y);

	//}}

	initCellNumbers(board);
}

void lose() {


}

void revealCell(struct Board* board, int x, int y) {
	struct Cell* cell = getCell(board, x, y);

	if (cell->revealed) return;
	if (cell->flagged) return;


	if (cell->mine) {
		lose();
		return;
	}

	cell->revealed = true;

	if (cell->mineNeighbors > 0) return;

	struct Cell* neighbors[9];
	getNeighbors(board, x, y, false, neighbors);

	for(int i = 0; i < 9; i++) {
		struct Cell* neighbor = neighbors[i];
		if(!neighbor->null) revealCell(board, neighbor->x, neighbor->y);
	}

	//for (int ox = -1; ox <= 1; ox++) {
	//for (int oy = -1; oy <= 1; oy++) {
	//	// no diagonal neighbors
	//	//if (abs(ox) == 1 && abs(oy) == 1) continue;

	//	if (x == 0 && y == 0) continue;

	//	struct Cell* neighbor = getCell(board, x + ox, y + oy);
	//	if (neighbor->invalid) continue;

	//	if (!neighbor->revealed) revealCell(board, x + ox, y + oy);
	//}}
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

	int width = 9;
	int height = 9;

	struct Cell cellData[width * height];

	struct State state = {
		.cursorX = 0,
		.cursorY = 0,

		.redraw = false,

		.board = {
			.width = width,
			.height = height,
			.data = cellData
		}
	};


	initBoard(&state.board);


	drawBoard(state.board);

	bool isFirstClick = true;
	while(1) {


		// Call WPAD_ScanPads each loop, this reads the latest controller states
		WPAD_ScanPads();

		// WPAD_ButtonsDown tells us which buttons were pressed in this loop
		// this is a "one shot" state which will not fire again until the button has been released
		u32 pressed = WPAD_ButtonsDown(0);
		u32 unpressed = WPAD_ButtonsUp(0);


		bool redraw = false;
		// left
		if (pressed & WPAD_BUTTON_UP) { cursorX--; redraw = true; }

		// right
		if (pressed & WPAD_BUTTON_DOWN) { cursorX++; redraw = true; }

		// up
		if (pressed & WPAD_BUTTON_RIGHT) { cursorY--; redraw = true; }

		// down
		if (pressed & WPAD_BUTTON_LEFT) { cursorY++; redraw = true; }

		if (cursorX < 0) cursorX = state.board.width-1;
		if (cursorX >= state.board.width) cursorX = 0;

		if (cursorY < 0) cursorY = board.height-1;
		if (cursorY >= state.board.height) cursorY = 0;



		struct Cell* cell = getCell(&state.board, cursorX, cursorY);

		if (pressed & WPAD_BUTTON_1 && !cell->revealed) {
			cell->flagged = !cell->flagged;

			redraw = true;
		}

		if (pressed & WPAD_BUTTON_2) {
			if (isFirstClick && !cell->flagged) {
				isFirstClick = false;
				firstClick(&state.board, cursorX, cursorY);

				struct Cell* neighbors[9];
				getNeighbors(&state.board, cursorX, cursorY, true, neighbors);

				for (int i = 0; i < 9; i++) {
					struct Cell* cell = neighbors[i];
					if (!cell->null) revealCell(&state.board, cell->x, cell->y);
				}

				//for (int ox = -1; ox <= 1; ox++) {
				//for (int oy = -1; oy <= 1; oy++) {
				//	revealCell(&board, cursorX + ox, cursorY + oy);

				//}}
			} else
				revealCell(&state.board, cursorX, cursorY);

			redraw = true;
		}

		if (redraw) drawBoard(state.board);



		// We return to the launcher application via exit
		if ( pressed & WPAD_BUTTON_HOME ) exit(0);

		// Wait for the next frame
		VIDEO_WaitVSync();
	}

	return 0;
}
