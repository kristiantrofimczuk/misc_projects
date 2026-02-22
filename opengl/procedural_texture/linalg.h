#ifndef LINALG_H
#define LINALG_H

typedef struct {
	float m[4][4];
} Mat4;

//#define Mat4 struct Mat4

typedef struct {
	float x;
	float y;
	float z;
	float w;
} Vec4;

//#define Vec4 struct Vec4


/*
 * Vec4 functions
 */

Vec4 Vec4_transform(Vec4 v, Mat4 m);


/*
 * Mat4 creation functions
 */

Mat4 Mat4_newEmpty();
Mat4 Mat4_newIdentity();
Mat4 Mat4_newTranslation(float tx, float ty, float tz);
Mat4 Mat4_newUniformScale(float s);
Mat4 Mat4_newRotationX(float ang);
Mat4 Mat4_newRotationY(float ang);
Mat4 Mat4_newRotationZ(float ang);
Mat4 Mat4_newPerspective(float fov, float aspect, float znear, float zfar);


/*
 * Functions that overwrite existing Mat4s
 */

void Mat4_makeEmpty(Mat4* m);
void Mat4_makeIdentity(Mat4* m);
void Mat4_makeTranslation(Mat4* m, float tx, float ty, float tz);
void Mat4_makeUniformScale(Mat4* m, float s);
void Mat4_makeRotationX(Mat4* m, float ang);
void Mat4_makeRotationY(Mat4* m, float ang);
void Mat4_makeRotationZ(Mat4* m, float ang);
void Mat4_makePerspective(Mat4* m, float fov, float aspect, float znear, float zfar);


/*
 * Functions that transform existing Mat4s
 */

void Mat4_translate(Mat4* m, float tx, float ty, float tz);
void Mat4_uniformScale(Mat4* m, float s);
void Mat4_rotateX(Mat4* m, float ang);
void Mat4_rotateY(Mat4* m, float ang);
void Mat4_rotateZ(Mat4* m, float ang);


// TODO: make these comments good
/*
 * Functions that make a Mat4 and its inverse simultaneously
 */

void Mat4_multi_makeTranslation(Mat4* m, Mat4* inv, float tx, float ty, float tz);
void Mat4_multi_makeUniformScale(Mat4* m, Mat4* inv, float s);
void Mat4_multi_makeRotationX(Mat4* m, Mat4* inv, float ang);
void Mat4_multi_makeRotationY(Mat4* m, Mat4* inv, float ang);
void Mat4_multi_makeRotationZ(Mat4* m, Mat4* inv, float ang);


/*
 * Functions that transfor
 */

void Mat4_multi_translate(Mat4* m, float tx, float ty, float tz);
void Mat4_multi_uniformScale(Mat4* m, float s);
void Mat4_multi_rotateX(Mat4* m, float ang);
void Mat4_multi_rotateY(Mat4* m, float ang);
void Mat4_multi_rotateZ(Mat4* m, float ang);



/*
 * Mat4 composition
 */

Mat4 Mat4_compose(Mat4 a, Mat4 b);


/*
 * debugging
 */
Mat4 Mat4_debug(Mat4 m, char* matName);

#endif
