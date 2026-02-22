#include <stdio.h>
#include <math.h>

#include "linalg.h"


/*
 * Vec4 functions
 */

Vec4 Vec4_transform(Vec4 v, Mat4 m) {
	Vec4 new;
	
	new.x = v.x * m.m[0][0] + v.y * m.m[1][0] + v.z * m.m[2][0] + v.w * m.m[3][0];
	new.y = v.x * m.m[0][1] + v.y * m.m[1][1] + v.z * m.m[2][1] + v.w * m.m[3][1];
	new.z = v.x * m.m[0][2] + v.y * m.m[1][2] + v.z * m.m[2][2] + v.w * m.m[3][2];
	new.w = v.x * m.m[0][3] + v.y * m.m[1][3] + v.z * m.m[2][3] + v.w * m.m[3][3];

	return new;
}


/*
 * Mat4 creation functions
 */

Mat4 Mat4_newEmpty() {
	Mat4 new;

	new.m[0][0] = 0.0f;
	new.m[0][1] = 0.0f;
	new.m[0][2] = 0.0f;
	new.m[0][3] = 0.0f;

	new.m[1][0] = 0.0f;
	new.m[1][1] = 0.0f;
	new.m[1][2] = 0.0f;
	new.m[1][3] = 0.0f;

	new.m[2][0] = 0.0f;
	new.m[2][1] = 0.0f;
	new.m[2][2] = 0.0f;
	new.m[2][3] = 0.0f;

	new.m[3][0] = 0.0f;
	new.m[3][1] = 0.0f;
	new.m[3][2] = 0.0f;
	new.m[3][3] = 0.0f;

	return new;
}

Mat4 Mat4_newIdentity() {
	Mat4 new = Mat4_newEmpty();

	new.m[0][0] = 1.0f;
	new.m[1][1] = 1.0f;
	new.m[2][2] = 1.0f;
	new.m[3][3] = 1.0f;

	return new;
}

Mat4 Mat4_newTranslation(float tx, float ty, float tz) {
	Mat4 new = Mat4_newIdentity();

	new.m[3][0] = tx;
	new.m[3][1] = ty;
	new.m[3][2] = tz;

	return new;
}

Mat4 Mat4_newUniformScale(float s) {
	Mat4 new = Mat4_newEmpty();

	new.m[0][0] = s;
	new.m[1][1] = s;
	new.m[2][2] = s;

	new.m[3][3] = 1.0f;

	return new;
}


Mat4 Mat4_newRotationX(float ang) {
	Mat4 new = Mat4_newEmpty();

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
	
	// X
	// 1, 0, 0
	new.m[0][0] = 1.0f;

	// Y
	// 0, cos(a), -sin(a)
	new.m[1][1] = c;
	new.m[1][2] = -s;

	// Z
	// 0, sin(a), cos(a)
	new.m[2][1] = s;
	new.m[2][2] = c;
	
	new.m[3][3] = 1.0f;

	return new;
}

Mat4 Mat4_newRotationY(float ang) {
	Mat4 new = Mat4_newEmpty();

	float c = cosf(ang);
	float s = sinf(ang);

	/*
	 *
	 *  c 0 s 0
	 *  0 1 0 0
	 * -s 0 c 0
	 *  0 0 0 1
	 *
	 */

	// X
	// cos(a), 0, sin(a)
	new.m[0][0] = c;
	new.m[0][2] = s;

	// Y
	// 0, 1, 0
	new.m[1][1] = 1.0f;

	// Z
	// -sin(a), 0, cos(a)
	new.m[2][0] = -s;
	new.m[2][2] = c;

	new.m[3][3] = 1.0f;

	return new;
}

Mat4 Mat4_newRotationZ(float ang) {
	Mat4 new = Mat4_newEmpty();

	float c = cosf(ang);
	float s = sinf(ang);

	/*
	 *
	 *  c s 0 0
	 * -s c 0 0
	 *  0 0 1 0
	 *  0 0 0 1
	 *
	 */

	// X
	// cos(a), sin(a), 0
	new.m[0][0] = c;
	new.m[0][1] = s;

	// Y
	// -sin(a), cos(a), 0
	new.m[1][0] = -s;
	new.m[1][1] = c;

	// Z
	// 0, 0, 1
	new.m[2][2] = 1.0f;

	new.m[3][3] = 1.0f;

	return new;
}

Mat4 Mat4_newPerspective(float fov, float aspect, float znear, float zfar) {
	Mat4 new = Mat4_newEmpty();

	float tFov = tan(fov / 2.0f);

	new.m[0][0] = 1.0f / (aspect * tFov);
	new.m[1][1] = 1.0f / tFov;

	// w' = -z
	new.m[2][3] = -1.0f;

	new.m[2][2] = -(zfar + znear) / (zfar - znear);

	new.m[3][2] = -(2.0f * znear * zfar) / (zfar - znear);

	return new;
}


/*
 * Functions that overwrite existing Mat4s
 */

void Mat4_makeEmpty(Mat4* m) {
	*m = Mat4_newEmpty();
}

void Mat4_makeIdentity(Mat4* m) {
	*m = Mat4_newIdentity();
}

void Mat4_makeTranslation(Mat4* m, float tx, float ty, float tz) {
	*m = Mat4_newTranslation(tx, ty, tz);
}

void Mat4_makeUniformScale(Mat4* m, float s) {
	*m = Mat4_newUniformScale(s);
}

void Mat4_makeRotationX(Mat4* m, float ang) {
	*m = Mat4_newRotationX(ang);
}

void Mat4_makeRotationY(Mat4* m, float ang) {
	*m = Mat4_newRotationY(ang);
}

void Mat4_makeRotationZ(Mat4* m, float ang) {
	*m = Mat4_newRotationZ(ang);
}

void Mat4_makePerspective(Mat4* m, float fov, float aspect, float znear, float zfar) {
	*m = Mat4_newPerspective(fov, aspect, znear, zfar);
}


/*
 * Functions that transform existing Mat4s
 */

void Mat4_translate(Mat4* m, float tx, float ty, float tz) {
	Mat4 mulMat = Mat4_newTranslation(tx, ty, tz);
	*m = Mat4_compose(*m, mulMat);
}

void Mat4_uniformScale(Mat4* m, float s) {
	Mat4 mulMat = Mat4_newUniformScale(s);
	*m = Mat4_compose(*m, mulMat);
}

void Mat4_rotateX(Mat4* m, float ang) {
	Mat4 mulMat = Mat4_newRotationX(ang);
	*m = Mat4_compose(*m, mulMat);
}

void Mat4_rotateY(Mat4* m, float ang) {
	Mat4 mulMat = Mat4_newRotationY(ang);
	*m = Mat4_compose(*m, mulMat);
}

void Mat4_rotateZ(Mat4* m, float ang) {
	Mat4 mulMat = Mat4_newRotationZ(ang);
	*m = Mat4_compose(*m, mulMat);
}


// TODO: make these comments good
/*
 * Functions that make a Mat4 and its inverse simultaneously
 */

void Mat4_multi_makeTranslation(Mat4* m, Mat4* inv, float tx, float ty, float tz) {
	*m = Mat4_newTranslation(tx, ty, tz);
	*inv = Mat4_newTranslation(-tx, -ty, -tz);
}

void Mat4_multi_makeUniformScale(Mat4* m, Mat4* inv, float s) {
	*m = Mat4_newUniformScale(s);
	*inv = Mat4_newUniformScale(1.0f / s);
}

void Mat4_multi_makeRotationX(Mat4* m, Mat4* inv, float ang) {
	*m = Mat4_newRotationX(ang);
	*inv = Mat4_newRotationX(-ang);
}

void Mat4_multi_makeRotationY(Mat4* m, Mat4* inv, float ang) {
	*m = Mat4_newRotationY(ang);
	*inv = Mat4_newRotationY(-ang);
}

void Mat4_multi_makeRotationZ(Mat4* m, Mat4* inv, float ang) {
	*m = Mat4_newRotationZ(ang);
	*inv = Mat4_newRotationZ(-ang);
}


/*
 * Functions that transfor
 */

void Mat4_multi_translate(Mat4* m, float tx, float ty, float tz) {
	Mat4 mulMat = Mat4_newTranslation(tx, ty, tz);
	*m = Mat4_compose(*m, mulMat);
}

void Mat4_multi_uniformScale(Mat4* m, float s) {
	Mat4 mulMat = Mat4_newUniformScale(s);
	*m = Mat4_compose(*m, mulMat);
}

void Mat4_multi_rotateX(Mat4* m, float ang) {
	Mat4 mulMat = Mat4_newRotationX(ang);
	*m = Mat4_compose(*m, mulMat);
}

void Mat4_multi_rotateY(Mat4* m, float ang) {
	Mat4 mulMat = Mat4_newRotationY(ang);
	*m = Mat4_compose(*m, mulMat);
}

void Mat4_multi_rotateZ(Mat4* m, float ang) {
	Mat4 mulMat = Mat4_newRotationZ(ang);
	*m = Mat4_compose(*m, mulMat);
}


/*
 * Mat4 composition
 */

Mat4 Mat4_compose(Mat4 a, Mat4 b) {
	Mat4 new;

	new.m[0][0] = a.m[0][0] * b.m[0][0] + a.m[0][1] * b.m[1][0] + a.m[0][2] * b.m[2][0] + a.m[0][3] * b.m[3][0];
	new.m[0][1] = a.m[0][0] * b.m[0][1] + a.m[0][1] * b.m[1][1] + a.m[0][2] * b.m[2][1] + a.m[0][3] * b.m[3][1];
	new.m[0][2] = a.m[0][0] * b.m[0][2] + a.m[0][1] * b.m[1][2] + a.m[0][2] * b.m[2][2] + a.m[0][3] * b.m[3][2];
	new.m[0][3] = a.m[0][0] * b.m[0][3] + a.m[0][1] * b.m[1][3] + a.m[0][2] * b.m[2][3] + a.m[0][3] * b.m[3][3];

	new.m[1][0] = a.m[1][0] * b.m[0][0] + a.m[1][1] * b.m[1][0] + a.m[1][2] * b.m[2][0] + a.m[1][3] * b.m[3][0];
	new.m[1][1] = a.m[1][0] * b.m[0][1] + a.m[1][1] * b.m[1][1] + a.m[1][2] * b.m[2][1] + a.m[1][3] * b.m[3][1];
	new.m[1][2] = a.m[1][0] * b.m[0][2] + a.m[1][1] * b.m[1][2] + a.m[1][2] * b.m[2][2] + a.m[1][3] * b.m[3][2];
	new.m[1][3] = a.m[1][0] * b.m[0][3] + a.m[1][1] * b.m[1][3] + a.m[1][2] * b.m[2][3] + a.m[1][3] * b.m[3][3];

	new.m[2][0] = a.m[2][0] * b.m[0][0] + a.m[2][1] * b.m[1][0] + a.m[2][2] * b.m[2][0] + a.m[2][3] * b.m[3][0];
	new.m[2][1] = a.m[2][0] * b.m[0][1] + a.m[2][1] * b.m[1][1] + a.m[2][2] * b.m[2][1] + a.m[2][3] * b.m[3][1];
	new.m[2][2] = a.m[2][0] * b.m[0][2] + a.m[2][1] * b.m[1][2] + a.m[2][2] * b.m[2][2] + a.m[2][3] * b.m[3][2];
	new.m[2][3] = a.m[2][0] * b.m[0][3] + a.m[2][1] * b.m[1][3] + a.m[2][2] * b.m[2][3] + a.m[2][3] * b.m[3][3];

	new.m[3][0] = a.m[3][0] * b.m[0][0] + a.m[3][1] * b.m[1][0] + a.m[3][2] * b.m[2][0] + a.m[3][3] * b.m[3][0];
	new.m[3][1] = a.m[3][0] * b.m[0][1] + a.m[3][1] * b.m[1][1] + a.m[3][2] * b.m[2][1] + a.m[3][3] * b.m[3][1];
	new.m[3][2] = a.m[3][0] * b.m[0][2] + a.m[3][1] * b.m[1][2] + a.m[3][2] * b.m[2][2] + a.m[3][3] * b.m[3][2];
	new.m[3][3] = a.m[3][0] * b.m[0][3] + a.m[3][1] * b.m[1][3] + a.m[3][2] * b.m[2][3] + a.m[3][3] * b.m[3][3];

	return new;
}

/*Mat4 Mat4_compose(Mat4 a, Mat4 b) {
	Mat4 new;

	Vec4 tmp;
	tmp = Vec4_transform( (Vec4) {.x=a.m[0][0], .y=a.m[0][1], .z=a.m[0][2], .w=a.m[0][3]}, b);
	new.m[0][0] = tmp.x;
	new.m[0][1] = tmp.y;
	new.m[0][2] = tmp.z;
	new.m[0][3] = tmp.w;

	tmp = Vec4_transform( (Vec4) {.x=a.m[1][0], .y=a.m[1][1], .z=a.m[1][2], .w=a.m[1][3]}, b);
	new.m[1][0] = tmp.x;
	new.m[1][1] = tmp.y;
	new.m[1][2] = tmp.z;
	new.m[1][3] = tmp.w;

	tmp = Vec4_transform( (Vec4) {.x=a.m[2][0], .y=a.m[2][1], .z=a.m[2][2], .w=a.m[2][3]}, b);
	new.m[2][0] = tmp.x;
	new.m[2][1] = tmp.y;
	new.m[2][2] = tmp.z;
	new.m[2][3] = tmp.w;

	tmp = Vec4_transform( (Vec4) {.x=a.m[3][0], .y=a.m[3][1], .z=a.m[3][2], .w=a.m[3][3]}, b);
	new.m[3][0] = tmp.x;
	new.m[3][1] = tmp.y;
	new.m[3][2] = tmp.z;
	new.m[3][3] = tmp.w;

	return new;
}
*/


/*
 * debugging
 */

Mat4 Mat4_debug(Mat4 m, char* matName) {
	printf("%s:\n%f %f %f %f\n%f %f %f %f\n%f %f %f %f\n%f %f %f %f\n", matName, m.m[0][0], m.m[0][1], m.m[0][2], m.m[0][3], m.m[1][0], m.m[1][1], m.m[1][2], m.m[1][3], m.m[2][0], m.m[2][1], m.m[2][2], m.m[2][3], m.m[3][0], m.m[3][1], m.m[3][2], m.m[3][3]);
}

