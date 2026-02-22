-- TODO: figure out how this works
--import qualified Data.Set as Set
import Data.Sequence


data Dir = North | South | East | West deriving (Eq, Show)

data Tree = Empty | Node Dir Tree Dir Tree deriving Show


allTreeExtensions :: Tree -> [Tree]
allTreeExtensions Empty = [Node dir1 Empty dir2 Empty | dir1 <- [North, South, East, West],
	dir2 <- [North, South, East, West],

	-- optimization, not strictly necessary
	dir1 /= dir2]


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



data Pixel = Empty | Line | Node deriving Show
data Canvas = Canvas Int Int (Seq Pixel)

newEmptyCanvas :: Int -> Int -> Canvas
newEmptyCanvas width height = Canvas width height $ replicate (width * height) EmptyPixel

pixelChar :: Pixel -> Char
pixelChar EmptyPixel = ' '
pixelChar LinePixel = '#'
pixelChar PointPixel = '@'


getPixel :: Canvas -> Int -> Int -> Pixel
getPixel (Canvas width _ data) x y = data !? (y * width + x)

setPixel :: Canvas -> Int -> Int -> Pixel
setPixel (Canvas width _ data) x y pixel = update (y * width + x) pixel data


data Line = Line (Int, Int) Dir Int
data LineDrawing = LineDrawing [Line]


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

lineDrawingMinMax :: LineDrawing -> Maybe (Int, Int, Int, Int)
lineDrawingMinMax (LineDrawing []) = Nothing
lineDrawingMinMax (LineDrawing (line@(Line (x1, y1) dir steps)):restOfLines) =
	case lineDrawingMinMax restOfLines of
		Nothing -> Just (minX, maxX, minY, maxY)
		Just (minX, maxX, minY, maxY) -> Just (min minX restMinX, max maxX restMaxX, min minY restMinY, max maxY restMaxY)

	where
		(x2, y2) = lineEndpoint line
		
		minX = min x1 x2
		maxX = max x1 x2

		minY = min y1 y2
		maxY = max y1 y2


lineDrawingDimensions :: LineDrawing -> (Int, Int)
lineDrawingDimensions (LineDrawing []) = (0, 0)
lineDrawingDimensions lineDrawing = (maxX - minX, maxY - minY)
	where (minX, maxX, minY, maxY) = lineDrawingMinMax lineDrawing

--calcLineDrawingDimensions :: LineDrawing -> (Int, Int)
--calcLineDrawingDimensions (LineDrawing []) = (0, 0)
--
--calcLineDrawingDimensions (LineDrawing (Line (x1, y1) dir steps):restOfLines) = (max maxX width - min minX width, max maxY height - min minY height)
--	where
--		x2 = x1 + (case dir of
--			East -> steps
--			West -> -steps
--			_ -> 0)
--
--		y2 = y1 + (case dir of
--North -> steps
--			South -> -steps
--			_ -> 0)
--
--		minX = min x1 x2
--		maxX = max x1 x2
--
--		minY = min y1 y2
--		maxY = max y1 y2
--
--		(width, height) = calcLineDrawingDimensions restOfLines


--calcLineDrawingDimensions (LineDrawing ( (Line ((x1, y1), (x2, y2)):restOfLines) ) = (max maxX width - min minX width, max maxY height - min minY height)
--	where
--		maxX = max x1 x2
--		minX = min x1 x2
--
--		maxY = max y1 y2
--		minY = min y1 y2
--
--		(width, height) = calcLineDrawingDimensions restOfLines


plotLineOnCanvas :: Canvas -> Line -> Canvas

plotLineOnCanvas canvas (Line _ _ 0) = canvas
plotLineOnCanvas canvas (Line (x, y) dir steps) = plotLineOnCanvas (setPixel canvas x y LinePixel) (Line newPos dir $ steps-1)
	where nextPos = case dir of
		North -> (x, y+1)
		South -> (x, y-1)
		East -> (x+1, y)
		West -> (x-1, y)


plotLineDrawingOnCanvas :: Canvas -> LineDrawing -> Canvas
plotLineDrawingOnCanvas canvas (LineDrawing lines) = foldl plotLineOnCanvas canvas lines


plotPointOnCanvas :: Canvas -> (Int, Int) -> Canvas
plotPointOnCanvas canvas (x, y) = setPixel canvas x y PointPixel

plotPointsOnCanvas :: Canvas -> [(Int, Int)] -> Canvas
plotPointsOnCanvas canvas points = foldl plotPointOnCanvas canvas lines


plotTreeOnCanvas canvas tree = plotPointsOnCanvas (plotLineDrawingOnCanvas canvas lineDrawing) $ treePoints (0, 0) tree
	where
		lineDrawing = treeToLineDrawing tree False
		points = treePoints (0, 0) tree

		(width, height) = calcLineDrawingDimensions lineDrawing


--lineDrawingToCanvas_internal :: Canvas -> LineDrawing -> Canvas
--lineDrawingToCanvas_internal canvas lineDrawing = 
--
--lineDrawingToCanvas :: LineDrawing -> Canvas
--lineDrawingToCanvas lineDrawing = lineDrawingToCanvas_internal $ newEmptyCanvas width height
--	where (width, height) = calcLineDrawingDimensions lineDrawing


--calcTreeDimensions :: Tree -> (Int, Int)
--calcTreeDimensions tree = (max xs - min xs + 1, max ys - min ys + 1)
--	where
--		points = treePoints (0, 0) tree
--
--		xs = map fst points
--		ys = map snd points


main :: IO ()
main = print $ validTreeDepthList 0 !! 2
--main = print $ last $ findValidTrees 0
--main = print $ map (treePoints (0, 0)) $ allTreesOfDepth 2

