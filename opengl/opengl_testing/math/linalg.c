#include <math.h>
//#include <stdio.h>

#include "linalg.h"

// TODO: add Vec3
// TODO: add versions of functions that return instead of outputting through pointers

void Vec4_copy(struct Vec4* out, struct Vec4 v) {
	out->x = v.x;
	out->y = v.y;
	out->z = v.z;
	out->w = v.w;
}

/*void Vec4_add(struct Vec4* out, struct Vec4 v) {
	out->x += v.x;
	out->y += v.y;
	out->z += v.z;
	out->w += v.w;
}*/

void Vec4_transform(struct Vec4* out, struct Mat4 m, struct Vec4 v) {
	out->x = v.x * m.m[0][0] + v.y * m.m[1][0] + v.z * m.m[2][0] + v.w * m.m[3][0];
	out->y = v.x * m.m[0][1] + v.y * m.m[1][1] + v.z * m.m[2][1] + v.w * m.m[3][1];
	out->z = v.x * m.m[0][2] + v.y * m.m[1][2] + v.z * m.m[2][2] + v.w * m.m[3][2];
	out->w = v.x * m.m[0][3] + v.y * m.m[1][3] + v.z * m.m[2][3] + v.w * m.m[3][3];
}

/*
	sx 0  0  0
	0  sy 0  0
	0  0  sz 0
	tx ty tz 1
*/

/*
 * Mat4 initialization functions
 */
void Mat4_makeEmpty(struct Mat4* m) {
	m->m[0][0] = 0.0f;
	m->m[0][1] = 0.0f;
	m->m[0][2] = 0.0f;
	m->m[0][3] = 0.0f;

	m->m[1][0] = 0.0f;
	m->m[1][1] = 0.0f;
	m->m[1][2] = 0.0f;
	m->m[1][3] = 0.0f;

	m->m[2][0] = 0.0f;
	m->m[2][1] = 0.0f;
	m->m[2][2] = 0.0f;
	m->m[2][3] = 0.0f;

	m->m[3][0] = 0.0f;
	m->m[3][1] = 0.0f;
	m->m[3][2] = 0.0f;
	m->m[3][3] = 0.0f;
}

void Mat4_makeIdentity(struct Mat4* m) {
	Mat4_makeEmpty(m);

	m->m[0][0] = 1.0f;
	m->m[1][1] = 1.0f;
	m->m[2][2] = 1.0f;

	// lol
	m->m[3][3] = 1.0f;
}

void Mat4_makePerspective(struct Mat4* m, float fov, float aspect, float znear, float zfar) {
	Mat4_makeEmpty(m);

	float tFov = tan(fov / 2.0f);

	m->m[0][0] = 1.0f / (aspect * tFov);
	m->m[1][1] = 1.0f / tFov;

	// w' = -z
	m->m[2][3] = -1.0f;

	m->m[2][2] = -(zfar + znear) / (zfar - znear);

	m->m[3][2] = -(2.0f * znear * zfar) / (zfar - znear);
}

void Mat4_makeTranslation(struct Mat4* m, float tx, float ty, float tz) {
	Mat4_makeIdentity(m);

	m->m[3][0] = tx;
	m->m[3][1] = ty;
	m->m[3][2] = tz;
}

void Mat4_makeUniformScale(struct Mat4* m, float s) {
	Mat4_makeEmpty(m);

	m->m[0][0] = s;
	m->m[1][1] = s;
	m->m[2][2] = s;

	// lol
	m->m[3][3] = 1.0f;
}

void Mat4_makeRotationZY(struct Mat4* m, float ang) {
	Mat4_makeEmpty(m);

	float c = cosf(ang);
	float s = sinf(ang);

	/*
	 *
	 * 1 0  0 0
	 * 0 c -s 0
	 * 0 s  c 0
	 * 0 0  0 1
	 *
	 */

	// 1, 0, 0
	m->m[0][0] = 1.0f;

	// 0, sin(a), cos(a)
	m->m[2][2] = c;
	m->m[2][1] = s;

	// 0, cos(a), -sin(a)
	m->m[1][2] = -s;
	m->m[1][1] = c;

	// lol
	m->m[3][3] = 1.0f;
}

/*
 * Creates a matrix which rotates around the Y axis, and stores the result in `m`
*/
void Mat4_makeRotationXZ(struct Mat4* m, float ang) {
	Mat4_makeEmpty(m);

	float c = cosf(ang);
	float s = sinf(ang);
	
	// X basis vector
	// cos(a), 0, sin(a)
	m->m[0][0] = c;
	m->m[0][2] = s;

	// Y basis vector. Points straight towards Y
	// 0, 1, 0
	m->m[1][1] = 1.0f;

	// Z basis vector. Just the X vector but rotated 90 degrees counterclockwise
	// -sin(a), 0, cos(a)
	m->m[2][0] = -s;
	m->m[2][2] = c;

	// lol
	m->m[3][3] = 1.0f;
}

/*
 * Creates a matrix which rotates around the Z axis, and stores the result in `m`
*/
void Mat4_makeRotationXY(struct Mat4* m, float ang) {
	Mat4_makeEmpty(m);

	float c = cosf(ang);
	float s = sinf(ang);

	// X basis vector
	// cos(a), sin(a), 0
	m->m[0][0] = c;
	m->m[0][1] = s;

	// Y basis vector
	m->m[1][0] = -s;
	m->m[1][1] = c;


	// Z basis vector. Points straight towards Z
	// 0, 0, 1
	m->m[2][2] = 1.0f;

	// lol
	m->m[3][3] = 1.0f;
}

/*
 *
 * Mat4 multi operations
 * makes it easier to generate a matrix, as well as its inverse, simultaneously
 *
 */

void Mat4_multi_makeTranslation(struct Mat4* m, struct Mat4* invm, float tx, float ty, float tz) {
	Mat4_makeIdentity(m);

	m->m[3][0] = tx;
	m->m[3][1] = ty;
	m->m[3][2] = tz;


	Mat4_makeIdentity(invm);

	invm->m[3][0] = -tx;
	invm->m[3][1] = -ty;
	invm->m[3][2] = -tz;
}

void Mat4_multi_makeUniformScale(struct Mat4* m, struct Mat4* invm, float s) {
	Mat4_makeEmpty(m);

	m->m[0][0] = s;
	m->m[1][1] = s;
	m->m[2][2] = s;

	// lol
	m->m[3][3] = 1.0f;


	Mat4_makeEmpty(invm);

	invm->m[0][0] = 1.0f / s;
	invm->m[1][1] = 1.0f / s;
	invm->m[2][2] = 1.0f / s;

	// lol
	invm->m[3][3] = 1.0f;
}

void Mat4_multi_makeRotationZY(struct Mat4* m, struct Mat4* invm, float ang) {
	Mat4_makeEmpty(m);

	float c = cosf(ang);
	float s = sinf(ang);

	/*
	 *
	 * 1 0  0 0
	 * 0 c -s 0
	 * 0 s  c 0
	 * 0 0  0 1
	 *
	 */

	// 1, 0, 0
	m->m[0][0] = 1.0f;

	// 0, sin(a), cos(a)
	m->m[2][2] = c;
	m->m[2][1] = s;

	// 0, cos(a), -sin(a)
	m->m[1][2] = -s;
	m->m[1][1] = c;

	// lol
	m->m[3][3] = 1.0f;



	Mat4_makeEmpty(invm);

	invm->m[0][0] = 1.0f;

	invm->m[2][2] = -c;
	invm->m[2][1] = -s;

	invm->m[1][2] = -(-s);
	invm->m[1][1] = -c;

	// lol
	invm->m[3][3] = 1.0f;
}

void Mat4_multi_makeRotationXZ(struct Mat4* m, struct Mat4* invm, float ang) {
	Mat4_makeEmpty(m);

	float c = cosf(ang);
	float s = sinf(ang);
	
	// X basis vector
	// cos(a), 0, sin(a)
	m->m[0][0] = c;
	m->m[0][2] = s;

	// Y basis vector. Points straight towards Y
	// 0, 1, 0
	m->m[1][1] = 1.0f;

	// Z basis vector. Just the X vector but rotated 90 degrees counterclockwise
	// -sin(a), 0, cos(a)
	m->m[2][0] = -s;
	m->m[2][2] = c;

	// lol
	m->m[3][3] = 1.0f;


	Mat4_makeEmpty(invm);

	invm->m[0][0] = -c;
	invm->m[0][2] = -s;

	invm->m[1][1] = 1.0f;

	invm->m[2][0] = -(-s);
	invm->m[2][2] = -c;

	// lol
	invm->m[3][3] = 1.0f;
}

void Mat4_multi_makeRotationXY(struct Mat4* m, struct Mat4* invm, float ang) {
	Mat4_makeEmpty(m);

	float c = cosf(ang);
	float s = sinf(ang);

	// X basis vector
	// cos(a), sin(a), 0
	m->m[0][0] = c;
	m->m[0][1] = s;

	// Y basis vector
	m->m[1][0] = -s;
	m->m[1][1] = c;


	// Z basis vector. Points straight towards Z
	// 0, 0, 1
	m->m[2][2] = 1.0f;

	// lol
	m->m[3][3] = 1.0f;



	Mat4_makeEmpty(invm);

	invm->m[0][0] = -c;
	invm->m[0][1] = -s;

	invm->m[1][0] = -(-s);
	invm->m[1][1] = -c;

	invm->m[2][2] = 1.0f;

	// lol
	invm->m[3][3] = 1.0f;
}

/*
 * Functions that modify existing Mat4s
 */

void Mat4_translate(struct Mat4* m, float tx, float ty, float tz) {
	struct Mat4 translateMat;
	Mat4_makeTranslation(&translateMat, tx, ty, tz);

	Mat4_compose(m, &translateMat, m);
}

void Mat4_uniformScale(struct Mat4* m, float s) {
	struct Mat4 scaleMat;
	Mat4_makeUniformScale(&scaleMat, s);

	Mat4_compose(m, &scaleMat, m);
}

void Mat4_rotateZY(struct Mat4* m, float ang) {
	struct Mat4 rotateMat;
	Mat4_makeRotationZY(&rotateMat, ang);

	Mat4_compose(m, &rotateMat, m);
}

void Mat4_rotateXZ(struct Mat4* m, float ang) {
	struct Mat4 rotateMat;
	Mat4_makeRotationXZ(&rotateMat, ang);

	Mat4_compose(m, &rotateMat, m);
}

void Mat4_rotateXY(struct Mat4* m, float ang) {
	struct Mat4 rotateMat;
	Mat4_makeRotationXY(&rotateMat, ang);

	Mat4_compose(m, &rotateMat, m);
}


/*
 * Multi functions
 */

void Mat4_multi_translate(struct Mat4* m, struct Mat4* invm, float tx, float ty, float tz) {
	struct Mat4 translateMat;
	struct Mat4 invTranslateMat;
	Mat4_multi_makeTranslation(&translateMat, &invTranslateMat, tx, ty, tz);


	Mat4_compose(m, &translateMat, m);
	Mat4_compose(invm, &invTranslateMat, invm);
}

void Mat4_multi_uniformScale(struct Mat4* m, struct Mat4* invm, float s) {
	struct Mat4 scaleMat;
	struct Mat4 invScaleMat;
	Mat4_multi_makeUniformScale(&scaleMat, &invScaleMat, s);

	Mat4_compose(m, &scaleMat, m);
	Mat4_compose(invm, &invScaleMat, invm);
}

void Mat4_multi_rotateZY(struct Mat4* m, struct Mat4* invm, float ang) {
	struct Mat4 rotateMat;
	struct Mat4 invRotateMat;
	Mat4_multi_makeRotationZY(&rotateMat, &invRotateMat, ang);

	Mat4_compose(m, &rotateMat, m);
	Mat4_compose(invm, &invRotateMat, invm);
}

void Mat4_multi_rotateXZ(struct Mat4* m, struct Mat4* invm, float ang) {
	struct Mat4 rotateMat;
	struct Mat4 invRotateMat;
	Mat4_multi_makeRotationXZ(&rotateMat, &invRotateMat, ang);

	Mat4_compose(m, &rotateMat, m);
	Mat4_compose(invm, &invRotateMat, invm);
}

void Mat4_multi_rotateXY(struct Mat4* m, struct Mat4* invm, float ang) {
	struct Mat4 rotateMat;
	struct Mat4 invRotateMat;
	Mat4_multi_makeRotationXY(&rotateMat, &invRotateMat, ang);

	Mat4_compose(m, &rotateMat, m);
	Mat4_compose(invm, &invRotateMat, invm);
}

// TODO: stop using pointers for a and b
// see `Vec4_transform`
/*
 * Multiplies matrix `b` by matrix `a` and stores the result in `out`
 *
 * Note that `out` can indeed be the same as `b`
*/
void Mat4_compose(struct Mat4* out, struct Mat4* a, struct Mat4* b) {
	/*
	The first basis vector of mat `out` equals the first basis
	vector of mat `b` multiplied by the entire matrix `a`
	*/

	// Saving the basis vectors of `b` before operating on it allows us to pass the same value for `out` and `b`
	float b_basis0[4] = {b->m[0][0], b->m[0][1], b->m[0][2], b->m[0][3]};

	// X component of the first basis vector of mat `out`
	out->m[0][0] = b_basis0[0] * a->m[0][0] + b_basis0[1] * a->m[1][0] + b_basis0[2] * a->m[2][0] + b_basis0[3] * a->m[3][0];

	// Y component of the first basis vector of mat `out`
	out->m[0][1] = b_basis0[0] * a->m[0][1] + b_basis0[1] * a->m[1][1] + b_basis0[2] * a->m[2][1] + b_basis0[3] * a->m[3][1];

	out->m[0][2] = b_basis0[0] * a->m[0][2] + b_basis0[1] * a->m[1][2] + b_basis0[2] * a->m[2][2] + b_basis0[3] * a->m[3][2];
	out->m[0][3] = b_basis0[0] * a->m[0][3] + b_basis0[1] * a->m[1][3] + b_basis0[2] * a->m[2][3] + b_basis0[3] * a->m[3][3];


	// Second basis vector

	float b_basis1[4] = {b->m[1][0], b->m[1][1], b->m[1][2], b->m[1][3]};

	out->m[1][0] = b_basis1[0] * a->m[0][0] + b_basis1[1] * a->m[1][0] + b_basis1[2] * a->m[2][0] + b_basis1[3] * a->m[3][0];
	out->m[1][1] = b_basis1[0] * a->m[0][1] + b_basis1[1] * a->m[1][1] + b_basis1[2] * a->m[2][1] + b_basis1[3] * a->m[3][1];
	out->m[1][2] = b_basis1[0] * a->m[0][2] + b_basis1[1] * a->m[1][2] + b_basis1[2] * a->m[2][2] + b_basis1[3] * a->m[3][2];
	out->m[1][3] = b_basis1[0] * a->m[0][3] + b_basis1[1] * a->m[1][3] + b_basis1[2] * a->m[2][3] + b_basis1[3] * a->m[3][3];


	// Third

	float b_basis2[4] = {b->m[2][0], b->m[2][1], b->m[2][2], b->m[2][3]};

	out->m[2][0] = b_basis2[0] * a->m[0][0] + b_basis2[1] * a->m[1][0] + b_basis2[2] * a->m[2][0] + b_basis2[3] * a->m[3][0];
	out->m[2][1] = b_basis2[0] * a->m[0][1] + b_basis2[1] * a->m[1][1] + b_basis2[2] * a->m[2][1] + b_basis2[3] * a->m[3][1];
	out->m[2][2] = b_basis2[0] * a->m[0][2] + b_basis2[1] * a->m[1][2] + b_basis2[2] * a->m[2][2] + b_basis2[3] * a->m[3][2];
	out->m[2][3] = b_basis2[0] * a->m[0][3] + b_basis2[1] * a->m[1][3] + b_basis2[2] * a->m[2][3] + b_basis2[3] * a->m[3][3];


	// Fourth

	float b_basis3[4] = {b->m[3][0], b->m[3][1], b->m[3][2], b->m[3][3]};

	out->m[3][0] = b_basis3[0] * a->m[0][0] + b_basis3[1] * a->m[1][0] + b_basis3[2] * a->m[2][0] + b_basis3[3] * a->m[3][0];
	out->m[3][1] = b_basis3[0] * a->m[0][1] + b_basis3[1] * a->m[1][1] + b_basis3[2] * a->m[2][1] + b_basis3[3] * a->m[3][1];
	out->m[3][2] = b_basis3[0] * a->m[0][2] + b_basis3[1] * a->m[1][2] + b_basis3[2] * a->m[2][2] + b_basis3[3] * a->m[3][2];
	out->m[3][3] = b_basis3[0] * a->m[0][3] + b_basis3[1] * a->m[1][3] + b_basis3[2] * a->m[2][3] + b_basis3[3] * a->m[3][3];
}







/*
 * Multiplies matrix `b` by matrix `a` and stores the result in `out`
*/
/*
void Mat4_compose(struct Mat4* out, struct Mat4* a, struct Mat4* b) {
	/\*
	The first basis vector of mat `out` equals the first basis
	vector of mat `b` multiplied by mat `a`
	*\/


	// X component of the first basis vector of mat `out`
	out->m[0][0] = b->m[0][0] * a->m[0][0] + b->m[0][1] * a->m[1][0] + b->m[0][2] * a->m[2][0] + b->m[0][3] * a->m[3][0];

	// Y component of the first basis vector of mat `out`
	out->m[0][1] = b->m[0][0] * a->m[0][1] + b->m[0][1] * a->m[1][1] + b->m[0][2] * a->m[2][1] + b->m[0][3] * a->m[3][1];

	out->m[0][2] = b->m[0][0] * a->m[0][2] + b->m[0][1] * a->m[1][2] + b->m[0][2] * a->m[2][2] + b->m[0][3] * a->m[3][2];
	out->m[0][3] = b->m[0][0] * a->m[0][3] + b->m[0][1] * a->m[1][3] + b->m[0][2] * a->m[2][3] + b->m[0][3] * a->m[3][3];


	// Second basis vector

	out->m[1][0] = b->m[1][0] * a->m[0][0] + b->m[1][1] * a->m[1][0] + b->m[1][2] * a->m[2][0] + b->m[1][3] * a->m[3][0];
	out->m[1][1] = b->m[1][0] * a->m[0][1] + b->m[1][1] * a->m[1][1] + b->m[1][2] * a->m[2][1] + b->m[1][3] * a->m[3][1];
	out->m[1][2] = b->m[1][0] * a->m[0][2] + b->m[1][1] * a->m[1][2] + b->m[1][2] * a->m[2][2] + b->m[1][3] * a->m[3][2];
	out->m[1][3] = b->m[1][0] * a->m[0][3] + b->m[1][1] * a->m[1][3] + b->m[1][2] * a->m[2][3] + b->m[1][3] * a->m[3][3];


	// Third

	out->m[2][0] = b->m[2][0] * a->m[0][0] + b->m[2][1] * a->m[1][0] + b->m[2][2] * a->m[2][0] + b->m[2][3] * a->m[3][0];
	out->m[2][1] = b->m[2][0] * a->m[0][1] + b->m[2][1] * a->m[1][1] + b->m[2][2] * a->m[2][1] + b->m[2][3] * a->m[3][1];
	out->m[2][2] = b->m[2][0] * a->m[0][2] + b->m[2][1] * a->m[1][2] + b->m[2][2] * a->m[2][2] + b->m[2][3] * a->m[3][2];
	out->m[2][3] = b->m[2][0] * a->m[0][3] + b->m[2][1] * a->m[1][3] + b->m[2][2] * a->m[2][3] + b->m[2][3] * a->m[3][3];


	// Fourth

	out->m[3][0] = b->m[3][0] * a->m[0][0] + b->m[3][1] * a->m[1][0] + b->m[3][2] * a->m[2][0] + b->m[3][3] * a->m[3][0];
	out->m[3][1] = b->m[3][0] * a->m[0][1] + b->m[3][1] * a->m[1][1] + b->m[3][2] * a->m[2][1] + b->m[3][3] * a->m[3][1];
	out->m[3][2] = b->m[3][0] * a->m[0][2] + b->m[3][1] * a->m[1][2] + b->m[3][2] * a->m[2][2] + b->m[3][3] * a->m[3][2];
	out->m[3][3] = b->m[3][0] * a->m[0][3] + b->m[3][1] * a->m[1][3] + b->m[3][2] * a->m[2][3] + b->m[3][3] * a->m[3][3];
}
*/
