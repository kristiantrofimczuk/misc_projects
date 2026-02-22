#include <math.h>

float clamp(float val, float min, float max) {
	return fmin(max, fmax(val, min));
}

float lerp(float a, float b, float t) {
	return a + t * (b - a);
}

