-- TODO: figure out how this works
--import qualified Data.Set as Set
--import Data.Sequence

import Data.List

data Dir = North | South | East | West deriving (Eq, Show)

data Tree = Empty | Node Dir Tree Dir Tree deriving Show


allTreeExtensions :: Tree -> [Tree]
--allTreeExtensions Empty = [Node dir1 Empty dir2 Empty | dir1 <- [North, South, East, West],
--	dir2 <- [North, South, East, West],
--
--	-- optimization, not strictly necessary
--	dir1 /= dir2]
allTreeExtensions Empty = [
	Node North Empty South Empty,
	Node North Empty East Empty,
	Node North Empty West Empty,

	Node South Empty East Empty,
	Node South Empty West Empty,

	Node West Empty East Empty]

--allTreeExtensions (Node dir1 tree1 dir2 tree2) = Node dir1 (allTreeExtensions tree1) dir2 (allTreeExtensions tree2)
allTreeExtensions (Node dir1 tree1 dir2 tree2) = [Node dir1 ext1 dir2 ext2 | ext1 <- allTreeExtensions tree1,
	ext2 <- allTreeExtensions tree2]



allTreesOfDepth :: Int -> [Tree]

allTreesOfDepth 0 = [Empty]
--allTreesOfDepth d = allTreeExtensions $ allTreesOfDepth $ d - 1
allTreesOfDepth d = allTreesOfDepth (d - 1) >>= allTreeExtensions



treePoints :: (Int, Int) -> Tree -> [(Int, Int)]

treePoints pos Empty = [pos]
--treePoints (Node North tree1 North tree2) = treePoints tree1
treePoints (x, y) (Node dir1 tree1 dir2 tree2) = (x, y) : (treePoints childPos1 tree1 ++ treePoints childPos2 tree2)
	where
		childPos1 = childPos dir1
		childPos2 = childPos dir2

		childPos dir = case dir of
			North -> (x, y+1)
			South -> (x, y-1)
			East -> (x+1, y)
			West -> (x-1, y)


--listHasDuplicate :: Ord a => Set.Set a -> [a] -> Bool
listHasDuplicate :: Eq a => [a] -> [a] -> Bool

listHasDuplicate seen [] = False
listHasDuplicate seen (x:xs) =
	--if Set.member x seen then True
	--else listHasDuplicate (Set.insert x seen) xs
	if elem x seen then True
	else listHasDuplicate (x : seen) xs


treeHasSelfCollision :: Tree -> Bool
treeHasSelfCollision tree = listHasDuplicate [] $ treePoints (0, 0) tree
--treeHasSelfCollision tree = listHasDuplicate Set.empty $ treePoints (0, 0) tree


findValidTreesAtDepth :: Int -> [Tree]
findValidTreesAtDepth n = filter (not . treeHasSelfCollision) $ allTreesOfDepth n


findValidTrees :: Int -> [Tree]
--findValidTrees n = (filter (not . treeHasSelfCollision) $ allTreesOfDepth n) ++ findValidTrees $ n+1
findValidTrees n =
	if null validTrees then []
	else validTrees ++ (findValidTrees $ n+1)

	where validTrees = findValidTreesAtDepth n


validTreeDepthList :: Int -> [[Tree]]
validTreeDepthList n =
	if null nextValidTrees then [findValidTreesAtDepth n]
	else findValidTreesAtDepth n : (validTreeDepthList $ n+1)

	where nextValidTrees = findValidTreesAtDepth $ n+1



-------------------
-- DRAWING STUFF --
-------------------


data Pixel = EmptyPixel | LinePixel | PointPixel deriving Show
--data Canvas = Canvas Int Int (Seq Pixel)
data Canvas = Canvas Int Int [Pixel]

newEmptyCanvas :: Int -> Int -> Canvas
newEmptyCanvas width height = Canvas width height $ replicate (width * height) EmptyPixel

pixelChar :: Pixel -> Char
pixelChar EmptyPixel = ' '
pixelChar LinePixel = '+'
pixelChar PointPixel = 'O'



update :: Int -> a -> [a] -> [a]
update ind new list = take ind list ++ [new] ++ drop (ind+1) list


getPixel :: Canvas -> Int -> Int -> Pixel
--getPixel (Canvas width _ data) x y = data !? (y * width + x)
--getPixel (Canvas width _ pixels) x y = index pixels $ y * width + x
getPixel (Canvas width _ pixels) x y = pixels !! (y * width + x)

setPixel :: Canvas -> Int -> Int -> Pixel -> Canvas
setPixel (Canvas width height pixels) x y pixel = Canvas width height $ update (y * width + x) pixel pixels



canvasToStr :: Canvas -> [Char]
canvasToStr (Canvas width height pixels) =
	if null restOfPixels then map pixelChar $ take width pixels
	else map pixelChar (take width pixels) ++ "\n" ++ (canvasToStr $ Canvas width height restOfPixels)
	where restOfPixels = drop width pixels



data Line = Line (Int, Int) Dir Int
--data LineDrawing = LineDrawing [Line]
data Drawing = PointDrawing [(Int, Int)] | LineDrawing [Line]


lineEndpoint :: Line -> (Int, Int)
lineEndpoint (Line (x1, y1) dir steps) = (x2, y2)
	where
		x2 = x1 + (case dir of
			East -> steps
			West -> -steps
			_ -> 0)

		y2 = y1 + (case dir of
			North -> steps
			South -> -steps
			_ -> 0)

drawingMinMax :: Drawing -> Maybe (Int, Int, Int, Int)
drawingMinMax (LineDrawing []) = Nothing
drawingMinMax (LineDrawing ((line@(Line (x1, y1) dir steps)):restOfLines)) =
	case drawingMinMax $ LineDrawing restOfLines of
		Nothing -> Just (minX, maxX, minY, maxY)
		Just (restMinX, restMaxX, restMinY, restMaxY) -> Just (min minX restMinX, max maxX restMaxX, min minY restMinY, max maxY restMaxY)

	where
		(x2, y2) = lineEndpoint line
		
		minX = min x1 x2
		maxX = max x1 x2

		minY = min y1 y2
		maxY = max y1 y2

drawingMinMax (PointDrawing []) = Nothing
drawingMinMax (PointDrawing ((x, y):restOfPoints)) =
	case drawingMinMax $ PointDrawing restOfPoints of
		Nothing -> Just (x, x, y, y)
		Just (restMinX, restMaxX, restMinY, restMaxY) -> Just (min x restMinX, max x restMaxX, min y restMinY, max y restMaxY)

drawingDimensions :: Drawing -> (Int, Int)
drawingDimensions (LineDrawing []) = (0, 0)
drawingDimensions (PointDrawing []) = (0, 0)
drawingDimensions drawing = (maxX - minX, maxY - minY)
	where Just (minX, maxX, minY, maxY) = drawingMinMax drawing


plotLineOnCanvas :: Canvas -> Line -> Canvas

plotLineOnCanvas canvas (Line _ _ 0) = canvas
plotLineOnCanvas canvas (Line (x, y) dir steps) = plotLineOnCanvas (setPixel canvas x y LinePixel) (Line nextPos dir $ steps-1)
	where nextPos = case dir of
		North -> (x, y+1)
		South -> (x, y-1)
		East -> (x+1, y)
		West -> (x-1, y)


--plotLineDrawingOnCanvas :: Canvas -> LineDrawing -> Canvas
--plotLineDrawingOnCanvas canvas (LineDrawing lines) = foldl plotLineOnCanvas canvas lines


plotPointOnCanvas :: Canvas -> (Int, Int) -> Canvas
plotPointOnCanvas canvas (x, y) = setPixel canvas x y PointPixel

--plotPointsOnCanvas :: Canvas -> [(Int, Int)] -> Canvas
--plotPointsOnCanvas canvas points = foldl plotPointOnCanvas canvas lines


plotDrawingOnCanvas :: Canvas -> Drawing -> Canvas
plotDrawingOnCanvas canvas (LineDrawing lines) = foldl plotLineOnCanvas canvas lines
plotDrawingOnCanvas canvas (PointDrawing points) = foldl plotPointOnCanvas canvas points


treeToLineDrawing :: (Int, Int) -> Tree -> Int -> Drawing
treeToLineDrawing _ Empty _ = LineDrawing []
treeToLineDrawing (x, y) (Node dir1 tree1 dir2 tree2) scale =
	LineDrawing $ [Line (x, y) dir1 scale, Line (x, y) dir2 scale] ++ lines1 ++ lines2

	where
		LineDrawing lines1 = treeToLineDrawing (childPos dir1) tree1 scale
		LineDrawing lines2 = treeToLineDrawing (childPos dir2) tree2 scale

		childPos dir = case dir of
			North -> (x, y + scale)
			South -> (x, y - scale)
			East -> (x + scale, y)
			West -> (x - scale, y)



treeToCanvas :: Tree -> Int -> Canvas
treeToCanvas tree scale = plotDrawingOnCanvas (plotDrawingOnCanvas canvas lineDrawing') pointDrawing''
	where
		lineDrawing@(LineDrawing lines) = treeToLineDrawing (0, 0) tree scale
		lineDrawing' = LineDrawing $ map (\(Line (x, y) dir steps) -> Line (x + abs minX, y + abs minY) dir steps) lines

		PointDrawing points = PointDrawing $ treePoints (0, 0) tree
		PointDrawing points' = PointDrawing $ map (\(x, y) -> (x * scale, y * scale)) points
		pointDrawing'' = PointDrawing $ map (\(x, y) -> (x + abs minX, y + abs minY)) points'

		--Just (minX, _, minY, _) = drawingMinMax lineDrawing'
		Just (minX, _, minY, _) = drawingMinMax lineDrawing

		--(width, height) = drawingDimensions lineDrawing''
		(width, height) = drawingDimensions lineDrawing'
		canvas = newEmptyCanvas (width+1) (height+1)

		--LineDrawing lines = treeToLineDrawing tree
		--lineDrawing'@(LineDrawing lines') = LineDrawing $ map (\(Line (x, y) dir steps) -> Line (x * scale, y * scale) dir $ steps * scale) lines
		--lineDrawing'' = LineDrawing $ map (\(Line (x, y) dir steps) -> Line (x + abs minX, y + abs minY) dir steps) lines'


--calcTreeDimensions :: Tree -> (Int, Int)
--calcTreeDimensions tree = (max xs - min xs + 1, max ys - min ys + 1)
--	where
--		points = treePoints (0, 0) tree
--
--		xs = map fst points
--		ys = map snd points


main :: IO ()
--main = putStrLn "a"
--main = putStrLn $ canvasToStr $ treeToCanvas (findValidTreesAtDepth 4 !! 0) 5

--main = print $ length $ findValidTreesAtDepth 4

main = foldl' (>>) (return ()) $ map (putStrLn . canvasToStr . flip treeToCanvas 5) $ findValidTreesAtDepth 3
--main = foldl' (>>) (return ()) $ map (putStrLn . canvasToStr . flip treeToCanvas 5) $ findValidTreesAtDepth 3

--main = foldr (flip (>>)) (return ()) $ map (output . canvasToStr . flip treeToCanvas 5) $ findValidTreesAtDepth 4
--	where output = putStrLn . (++ ("\n\n" ++ replicate 25 '-' ++ "\n"))

--main = print $ last $ findValidTrees 0
--main = print $ map (treePoints (0, 0)) $ allTreesOfDepth 2

