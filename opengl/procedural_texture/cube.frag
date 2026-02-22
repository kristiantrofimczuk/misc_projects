#version 330 core
out vec4 FragColor;


in vec3 FragPos;
in vec3 Normal;
in vec2 TexCoord;

flat in int FaceID;


uniform mat4 model;
uniform mat4 view;
uniform mat4 projection;

uniform float time;


#define PI 3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679
#define TAU (PI * 2.)

#define nsin(x) (sin(x)/2.+.5)
#define ncos(x) (cos(x)/2.+.5)

#define sqWave(x) (sign(mod((x) - .5, 2.) - 1.))

void main() {
	vec3 col;

	//col = vec3(sin(TexCoord.x * 10. * PI * 2.) + sin(TexCoord.y * 10. * PI * 2.));
	//col += 2.;
	//col /= 4.;

	vec3 colors[6] = vec3[6](vec3(1.), vec3(1.,1.,0.), vec3(0.,0.,1.), vec3(0.,1.,0.), vec3(1.,0.,0.), vec3(1.,.5,0.));

	col = colors[FaceID];

	vec2 coord = TexCoord - vec2(.5);
	float dist = distance(TexCoord, vec2(.5));

	float xLines = 1. - ncos(coord.x * TAU * 3.);
	xLines = pow(xLines, 30.);
	xLines = 1. - xLines;

	float yLines = 1. - ncos(coord.y * TAU * 3.);
	yLines = pow(yLines, 30.);
	yLines = 1. - yLines;

	col *= xLines;
	col *= yLines;



	int whichPattern = int(mod(FaceID, 2.));
	//int whichColor = int(mod(FaceID, 3));

	float circlePattern = nsin(dist * TAU * 4. + time*6.);
	float spiralPattern = nsin(atan(coord.y, coord.x) * 5. + time * 6. - dist * TAU);

	float val = whichPattern == 0 ? circlePattern : spiralPattern;
	col *= val;

	//col = vec3(whichColor == 0 ? val : 0., whichColor == 1 ? val : 0., whichColor == 2 ? val : 0.);

	col = pow(max(col, 0.), vec3(1. / 2.2));
	FragColor = vec4(col, 1.);







	//FragColor = vec4(1.);


	/*vec2 sc = ivec2(gl_FragCoord.xy/32./4.);

	float green = float(mod(sc.x + sc.y, 2))/4.;

	ivec2 ind = ivec2(mod(gl_FragCoord.x/32., 4), mod(gl_FragCoord.y/32., 4));
	float lol = model[ind.x][ind.y];

	if (lol >= 0.) {
		FragColor = vec4(0., green, lol, 1.);
	} else {
		FragColor = vec4(abs(lol), green, 0., 1.);
	}*/
}
