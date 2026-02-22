A program that generates spoofed share links for The New York Times's games

A share link contains information like date solved, time taken to solve, etc.  
This part of the query string is md5 hashed and put into a parameter called `c`

If you send the link to someone, then they see an embed with the user's stats (i.e. how well they did)  
The stats won't appear however, if the value of `c` doesn't match the hash of the rest of the query string

This program adds the hash to the link so it shows up properly

Check this out, I beat the mini crossword puzzle on January 1st, in the year 100, and it only took me one second:  
`https://www.nytimes.com/badges/games/mini.html?d=0100-01-01&t=1&c=8465f54d4ff3ddea603a3ccf3caeab0a&smid=url-share` (you'll need to paste it somewhere to see the embed)

