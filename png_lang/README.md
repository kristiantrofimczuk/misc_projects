An esoteric programming language where programs are image files. Instructions are represented by certain 16x16 icons which do specific things when the cursor goes over them

If a cell's image data doesn't match any of the icons with specific meanings, then it can be to identify a value. Basically instead of variable names, you can use little pictures to represent a variable's purpose

Currently the background must be non-white due to a bug with how characters in strings are recognized

Included is a program `mandelbrot.png` which generates ASCII art of the mandelbrot set. It takes a long time to render, so I should probably reduce the render's resollution

### TODO
- Add more features
- Specify the features I'm thinking of in this very TODO list
- Document the language
- Fix the bug with how space characters are recognized
- Reduce the resolution of the mandelbrot render
- Implement an icon that halts the program (currently there's just an X that doesn't do anything)

