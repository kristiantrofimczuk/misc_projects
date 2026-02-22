A while ago I started wondering what the largest binary tree you can fit on a 2D plane is, according to some rules.

The rules are:
- Each node must have two or zero connections coming from it
- All of the terminal nodes must have the same depth as eachother
- The connections need to be at intervals of 90 degrees
- The connections must be the same length as eachother

The best answer I could come up with is this:
```
          +         +
          |         |
          |         |
          |         |
          |         |
     +    +----+    +----+
     |    |         |
     |    |         |
     |    |         |
     |    |         |
+----+----+         +----+----+
          |         |    |
          |         |    |
          |         |    |
          |         |    |
     +    +----+----+    +
     |    |         |
     |    |         |
     |    |         |
     |    |         |
+----+----+         +----+----+
          |         |    |
          |         |    |
          |         |    |
          |         |    |
     +----+    +----+    +
          |         |
          |         |
          |         |
          |         |
          +         +
```
(This tree is also used as one of the maps in `_old_projects/maze`)

I wrote this program to brute-force search for trees meeting the requirements and draw diagrams of them. It works for depths of 3 but completely stalls when searching for trees with depth 4

You can change the depth on line 265

