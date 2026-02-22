
void mainImage( out vec4 fragColor, in vec2 fragCoord )
{
    vec2 uv = fragCoord - iResolution.xy/2.;
    uv /= iResolution.y;


    float ang = atan(uv.y, uv.x);
    float d = length(uv);
    
    
    float b = float(int(ang*100. + fract(iTime*100.)*20. + fract(iTime*3.)*80.) ^ int(d*400. + sin(iTime*9.)*100.))/900.;
    float c = float(int(sin(ang*10.+iTime*10.)*2.) ^ int( d*10.))/10.;
    
    b *= c;
    b = fract(b - iTime);
    
    vec3 col;
    col = vec3(b);
    
    
    col = pow(col, vec3(1./2.2));

    // Output to screen
    fragColor = vec4(col,1.0);
}

