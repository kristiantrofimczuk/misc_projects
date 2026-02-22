#include <stdio.h>
#include <stdlib.h>
#include <gccore.h>
#include <wiiuse/wpad.h>

#include <math.h>

static void *xfb = NULL;
static GXRModeObj *rmode = NULL;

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
	printf("\x1b[2;0H");


	printf("Hello World!\n");


	bool changing_freq = false;
	bool changing_amp = false;

	float freq = 6.0f;
	float amp = 15.0f;

	float t = 0.0f;
	while(1) {


		int s = (int) (amp + sinf(t * freq) * amp);
		t += 0.01f;

		if (!changing_amp && !changing_freq)
			printf("           ");
		if (changing_freq)
			printf("freq %2.2f ", freq);
		if (changing_amp)
			printf("amp  %2.2f ", amp);

		for (int i = 0; i < s; i++) {
			printf(" ");
		}

		printf("#\n");


		// Call WPAD_ScanPads each loop, this reads the latest controller states
		WPAD_ScanPads();

		// WPAD_ButtonsDown tells us which buttons were pressed in this loop
		// this is a "one shot" state which will not fire again until the button has been released
		u32 pressed = WPAD_ButtonsDown(0);
		u32 held = WPAD_ButtonsHeld(0);

		if (pressed & WPAD_BUTTON_1) { changing_freq = true; changing_amp = false; }
		if (pressed & WPAD_BUTTON_2) { changing_freq = false; changing_amp = true; }
		if (pressed & WPAD_BUTTON_B) { changing_freq = false; changing_amp = false; }

		if (held & WPAD_BUTTON_MINUS) {
			if (changing_freq) freq -= 0.01f;
			if (changing_amp) amp -= 0.01f;
		}

		if (held & WPAD_BUTTON_PLUS) {
			if (changing_freq) freq += 0.01f;
			if (changing_amp) amp += 0.01f;
		}


		if (freq < 0.0f) freq = 0.0f;
		if (freq > 10.0f) freq = 10.0f;

		if (amp < 0.0f) amp = 0.0f;
		if (amp > 30.0f) amp = 30.0f;

		// We return to the launcher application via exit
		if ( pressed & WPAD_BUTTON_HOME ) exit(0);

		// Wait for the next frame
		VIDEO_WaitVSync();
	}

	return 0;
}
