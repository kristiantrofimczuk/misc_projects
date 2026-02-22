
#define tri(x) ( abs( mod(x, 2.) - 1. ) *2.-1.)
#define D(p) tri(distance(uv, p)*3.)

vec2 uv;
float l(vec2 a, vec2 b, vec2 c, vec2 d) {

    return tri( iTime+(D(a) + D(b) + D(c) + D(d)) * 5.);
}


void mainImage( out vec4 fragColor, in vec2 fragCoord )
{
    uv = fragCoord - iResolution.xy/2.;
    uv /= iResolution.y;
    
    vec2 a=vec2(-.5,-.5);
    vec2 b=vec2(-.5,.5);
    vec2 c=vec2(.15,-.5);
    vec2 d=vec2(.5,.5);
    
    
    
    vec3 col = vec3(
        l(a,b,c,d),
        l(a+vec2(-.4214,.3),b,c,d),
        l(a,b+vec2(-.1,.1),c,d)
    
    );
    
    col = pow(max(col, 0.), vec3(1./2.2));

    // Output to screen
    fragColor = vec4(col,1.0);
}

