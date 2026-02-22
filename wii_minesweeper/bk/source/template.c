#include <stdio.h>
#include <stdlib.h>
#include <gccore.h>
#include <wiiuse/wpad.h>

#include <time.h>
#include <math.h>

static void *xfb = NULL;
static GXRModeObj *rmode = NULL;



struct Cell {
	bool flagged;
	bool revealed;
	bool mine;
	int mine_neighbors;
};


struct Cell board[81];

int cursorX = 0;
int cursorY = 0;


float frand() {
	return ((float) rand()) / RAND_MAX;
}

void initBoard() {
	srand(time(NULL));

	for (int i = 10; i--;) {

		while (true) {
			int x = (int) (frand() * 8.0f);
			int y = (int) (frand() * 8.0f);

			if (board[y * 9 + x].mine) continue;

			board[y * 9 + x].mine = true;
			break;
		}

	}

}

char cellIcon(struct Cell cell) {
	if (cell.flagged) {
		return 'F';
	}

	if (!cell.revealed) {
		return '?';
	}

	return " 12345678"[cell.mine_neighbors];
}

// +-+-+-+-+
// | | | | |
// +-+-+-+-+
// | | | | |
// +-+-+-+-+

void drawBoard() {
	//printf("\x1b[0;0H");
	printf("\x1b[2J");
	printf("\x1b[H");

	for (int y = 0; y < 9 * 2 + 1; y++) {
		for(int x = 0; x < 9 * 2 + 1; x++) {


			bool x_odd = x & 1;
			bool y_odd = y & 1;

			bool x_even = !x_odd;
			bool y_even = !y_odd;


			if (x_even && y_even) {
				printf("+");
			}
			if(x_odd && y_even) {
				printf("-");
			}
			if(x_even && y_odd) {
				printf("|");
			}
			if(x_odd && y_odd) {
				int ix = (x - 1) / 2;
				int iy = (y - 1) / 2;

				printf("%c", cellIcon(board[iy * 9 + ix]));

			}



		}
		printf("\n");
	}


	// top
	printf("\x1b[%i;%iH",cursorY*2, cursorX*2);
	printf("###");

	// bottom
	printf("\x1b[%i;%iH",cursorY*2 + 2, cursorX*2);
	printf("###");


	// left
	printf("\x1b[%i;%iH",cursorY*2 + 1, cursorX*2);
	printf("#");


	// right
	printf("\x1b[%i;%iH",cursorY*2 + 1, cursorX*2 + 2);
	printf("#");
	
	printf("\x1b[H");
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


	// The console understands VT terminal escape codes
	// This positions the cursor on row 2, column 0
	// we can use variables for this with format codes too
	// e.g. printf ("\x1b[%d;%dH", row, column );
	//printf("\x1b[2;0H");


	//printf("Hello World!\n");

	//printf("\x1b[0;0H");
	//printf("A");


	drawBoard();
	while(1) {


		// Call WPAD_ScanPads each loop, this reads the latest controller states
		WPAD_ScanPads();

		// WPAD_ButtonsDown tells us which buttons were pressed in this loop
		// this is a "one shot" state which will not fire again until the button has been released
		u32 pressed = WPAD_ButtonsDown(0);


		bool redraw = false;
		// left
		if (pressed & WPAD_BUTTON_UP) { cursorX--; redraw = true; }

		// right
		if (pressed & WPAD_BUTTON_DOWN) { cursorX++; redraw = true; }

		// up
		if (pressed & WPAD_BUTTON_RIGHT) { cursorY--; redraw = true; }

		// down
		if (pressed & WPAD_BUTTON_LEFT) { cursorY++; redraw = true; }

		if (cursorX < 0) cursorX = 8;
		if (cursorX > 8) cursorX = 0;

		if (cursorY < 0) cursorY = 8;
		if (cursorY > 8) cursorY = 0;


		if (pressed & WPAD_BUTTON_1) {
			struct Cell* cell = &board[cursorY * 9 + cursorX];
			cell->flagged = !cell->flagged;

			redraw = true;
		}

		if (pressed & WPAD_BUTTON_2) {

		}

		if (redraw) drawBoard();



		// We return to the launcher application via exit
		if ( pressed & WPAD_BUTTON_HOME ) exit(0);

		// Wait for the next frame
		VIDEO_WaitVSync();
	}

	return 0;
}
