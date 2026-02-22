#version 330 core

layout (location = 0) in vec3 aPos;
layout (location = 1) in vec3 aNormal;
layout (location = 2) in vec2 aTexCoord;


out vec3 FragPos;
out vec3 Normal;
out vec2 TexCoord;

flat out int FaceID;


uniform mat4 model;
uniform mat4 view;
uniform mat4 projection;

uniform float time;

#define nsin(x) (sin(x)/2.+.5)
#define tWave(x) abs(mod(x,2.)-1.)

void main() {

	//vec3 prePos = aPos * mix(1., 2., nsin(time*8. + float(gl_VertexID)));
	vec3 prePos = aPos * mix(.5, 2., nsin(time*5.));
	//vec3 prePos = aPos * mix(.5, 2., tWave(time*2.));
	vec4 pos = vec4(prePos, 1.);

	gl_Position = projection * view * model * pos;

	FaceID = int(float(gl_VertexID) / 6.);

	//gl_Position = vec4(aPos,1.);

	//mat4 m = mat4(vec4(1.,0.,0.,0.), vec4(0.,1.,0.,0.), vec4(0.,0.,1.,0.), vec4(0.,0.,-5.,1.));
	//gl_Position = projection * m * vec4(aPos, 1.);
	//gl_Position.xy *= 50.0;

	//gl_Position.x += sin(time)/4.;


	FragPos = (view * model * pos).xyz;


	// TODO: send inverted mat from cpu instead of calculating here
	// TODO: understand this
	Normal = mat3(transpose(inverse(view * model))) * aNormal;

	TexCoord = aTexCoord;
}

