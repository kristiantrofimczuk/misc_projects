#ifndef LINALG_H
#define LINALG_H

struct Mat4 {
	float m[4][4];
};

struct Vec4 {
	float x;
	float y;
	float z;
	float w;
};

void Vec4_copy(struct Vec4* out, struct Vec4 v);
//void Vec4_add(struct Vec4* out, struct Vec4 v);
void Vec4_transform(struct Vec4* out, struct Mat4 m, struct Vec4 v);

void Mat4_makeEmpty(struct Mat4* m);
void Mat4_makeIdentity(struct Mat4* m);

void Mat4_makePerspective(struct Mat4* m, float fov, float aspect, float znear, float zfar);

void Mat4_makeTranslation(struct Mat4* m, float tx, float ty, float tz);
void Mat4_makeUniformScale(struct Mat4* m, float s);
void Mat4_makeRotationZY(struct Mat4* m, float ang);
void Mat4_makeRotationXZ(struct Mat4* m, float ang);
void Mat4_makeRotationXY(struct Mat4* m, float ang);

void Mat4_multi_makeTranslation(struct Mat4* m, struct Mat4* invm, float tx, float ty, float tz);
void Mat4_multi_makeUniformScale(struct Mat4* m, struct Mat4* invm, float s);
void Mat4_multi_makeRotationZY(struct Mat4* m, struct Mat4* invm, float ang);
void Mat4_multi_makeRotationXZ(struct Mat4* m, struct Mat4* invm, float ang);
void Mat4_multi_makeRotationXY(struct Mat4* m, struct Mat4* invm, float ang);

void Mat4_translate(struct Mat4* m, float tx, float ty, float tz);
void Mat4_uniformScale(struct Mat4* m, float s);
void Mat4_rotateZY(struct Mat4* m, float ang);
void Mat4_rotateXZ(struct Mat4* m, float ang);
void Mat4_rotateXY(struct Mat4* m, float ang);

void Mat4_multi_translate(struct Mat4* m, struct Mat4* invm, float tx, float ty, float tz);
void Mat4_multi_uniformScale(struct Mat4* m, struct Mat4* invm, float s);
void Mat4_multi_rotateZY(struct Mat4* m, struct Mat4* invm, float ang);
void Mat4_multi_rotateXZ(struct Mat4* m, struct Mat4* invm, float ang);
void Mat4_multi_rotateXY(struct Mat4* m, struct Mat4* invm, float ang);



void Mat4_compose(struct Mat4* out, struct Mat4* a, struct Mat4* b);

#endif
