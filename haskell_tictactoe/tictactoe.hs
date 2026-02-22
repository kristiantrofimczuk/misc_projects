import Data.Char

-- https://stackoverflow.com/questions/58780928/how-do-i-define-a-data-type-consisting-of-other-data-types
data Symbol = X | O

data Cell = Empty | Mark Symbol
type Board = ((Cell, Cell, Cell), (Cell, Cell, Cell), (Cell, Cell, Cell))

data Turn = Turn Symbol

data Winner = Tie | Win Symbol

getCell :: Board -> Int -> Int -> Cell
getCell ((a0, _, _), (_, _, _), (_, _, _)) 0 0 = a0
getCell ((_, b0, _), (_, _, _), (_, _, _)) 1 0 = b0
getCell ((_, _, c0), (_, _, _), (_, _, _)) 2 0 = c0

getCell ((_, _, _), (a1, _, _), (_, _, _)) 0 1 = a1
getCell ((_, _, _), (_, b1, _), (_, _, _)) 1 1 = b1
getCell ((_, _, _), (_, _, c1), (_, _, _)) 2 1 = c1

getCell ((_, _, _), (_, _, _), (a2, _, _)) 0 2 = a2
getCell ((_, _, _), (_, _, _), (_, b2, _)) 1 2 = b2
getCell ((_, _, _), (_, _, _), (_, _, c2)) 2 2 = c2


setCell :: Board -> Cell -> Int -> Int -> Board
setCell ((_, b0, c0), (a1, b1, c1), (a2, b2, c2)) new 0 0 = ((new, b0, c0), (a1, b1, c1), (a2, b2, c2))
setCell ((a0, _, c0), (a1, b1, c1), (a2, b2, c2)) new 1 0 = ((a0, new, c0), (a1, b1, c1), (a2, b2, c2))
setCell ((a0, b0, _), (a1, b1, c1), (a2, b2, c2)) new 2 0 = ((a0, b0, new), (a1, b1, c1), (a2, b2, c2))

setCell ((a0, b0, c0), (_, b1, c1), (a2, b2, c2)) new 0 1 = ((a0, b0, c0), (new, b1, c1), (a2, b2, c2))
setCell ((a0, b0, c0), (a1, _, c1), (a2, b2, c2)) new 1 1 = ((a0, b0, c0), (a1, new, c1), (a2, b2, c2))
setCell ((a0, b0, c0), (a1, b1, _), (a2, b2, c2)) new 2 1 = ((a0, b0, c0), (a1, b1, new), (a2, b2, c2))

setCell ((a0, b0, c0), (a1, b1, c1), (_, b2, c2)) new 0 2 = ((a0, b0, c0), (a1, b1, c1), (new, b2, c2))
setCell ((a0, b0, c0), (a1, b1, c1), (a2, _, c2)) new 1 2 = ((a0, b0, c0), (a1, b1, c1), (a2, new, c2))
setCell ((a0, b0, c0), (a1, b1, c1), (a2, b2, _)) new 2 2 = ((a0, b0, c0), (a1, b1, c1), (a2, b2, new))

cellIs :: Cell -> Cell -> Bool
cellIs cell Empty = case cell of
	Empty -> True
	_ -> False

cellIs cell (Mark X) = case cell of
	Mark X -> True
	_ -> False

cellIs cell (Mark O) = case cell of
	Mark O -> True
	_ -> False

-- NOTE: is it possible to overload show?
cellToStr :: Cell -> String
cellToStr cell =
	case cell of
		Empty -> " "
		Mark X -> "X"
		Mark O -> "O"

printBoard :: Board -> IO ()
printBoard board =
	putStrLn $
		"2   " ++ (cell 0 2) ++ " | " ++ (cell 1 2) ++ " | " ++ (cell 2 2) ++ "\n" ++
		"   ---+---+---\n" ++
		"1   " ++ (cell 0 1) ++ " | " ++ (cell 1 1) ++ " | " ++ (cell 2 1) ++ "\n" ++
		"   ---+---+---\n" ++
		"0   " ++ (cell 0 0) ++ " | " ++ (cell 1 0) ++ " | " ++ (cell 2 0) ++ "\n" ++
		"    a   b   c"

	where cell x y = cellToStr $ getCell board x y
	--where cell = cellToStr . (getCell board)
	--where cell = (cellToStr . getCell) board

askForCoords :: Board -> Turn -> IO (Int, Int)
askForCoords board turn =
	(putStrLn $ (case turn of
		Turn X -> "X"
		Turn O -> "O") ++ "'s turn") >>
	getLine >>= (\input -> (case input of
		"a0" -> return (0, 0)
		"b0" -> return (1, 0)
		"c0" -> return (2, 0)

		"a1" -> return (0, 1)
		"b1" -> return (1, 1)
		"c1" -> return (2, 1)

		"a2" -> return (0, 2)
		"b2" -> return (1, 2)
		"c2" -> return (2, 2)

		_ -> putStrLn "Invalid coordinates!\n" >> askForCoords board turn))
	>>= (\(x, y) -> case getCell board x y of
		Empty -> return (x, y)
		_ -> putStrLn "That cell has already been played\n" >> askForCoords board turn)

roundEnd :: Board -> Winner -> IO ()
roundEnd board winner =
	printBoard board >>
	(putStrLn $ "Game over! " ++ (case winner of
		Tie -> "It was a tie."
		Win X -> "X won."
		Win O -> "O won.") ++ "\n") >>
	putStrLn("Play again? (Y/n)") >>
	getLine >>=
	(\input -> case map toLower input of
		"y" -> main
		"n" -> return ()

		_ -> main)

type TieIsImpossible = ()
tieIsImpossible = ()

type TieIsPossible = ()
tieIsPossible = ()

type LineNoWinner = Either TieIsImpossible TieIsPossible

type LineData = Either Symbol LineNoWinner


checkLine :: (Cell, Cell, Cell) -> LineData
checkLine (a, b, c) =
	if (cellIs a Empty) || (cellIs b Empty) || (cellIs c Empty) then Right (Left tieIsImpossible)
	else if (cellIs a (Mark X)) && (cellIs b (Mark X)) && (cellIs c (Mark X)) then Left X
	else if (cellIs a (Mark O)) && (cellIs b (Mark O)) && (cellIs c (Mark O)) then Left O
	else Right (Right tieIsPossible)


processLineData :: LineData -> LineData -> LineData
processLineData lineData1 lineData2 = lineData1 >>= (\lineData1Right -> lineData2 >>= ( \lineData2Right -> Right (lineData1Right >> lineData2Right) ))

getWinner :: Board -> Maybe Winner
getWinner board =
	case (foldl processLineData (Right (Right tieIsPossible) ) $ map checkLine [
		-- rows
		(cell 0 0, cell 1 0, cell 2 0),
		(cell 0 1, cell 1 1, cell 2 1),
		(cell 0 2, cell 1 2, cell 2 2),

		-- columns
		(cell 0 0, cell 0 1, cell 0 2),
		(cell 1 0, cell 1 1, cell 1 2),
		(cell 2 0, cell 2 1, cell 2 2),

		-- diagonals
		(cell 0 0, cell 1 1, cell 2 2),
		(cell 0 2, cell 1 1, cell 2 0)]) of
			Left X -> Just (Win X)
			Left O -> Just (Win O)

			Right (Left tieIsImpossible) -> Nothing
			Right (Right tieIsPossible) -> Just Tie

	--where cell x y = getCell board x y
	where cell = getCell board

doTurnX :: Board -> IO ()
doTurnX board =
	printBoard board >>
	askForCoords board (Turn X) >>=
	(\(x, y) -> return $ setCell board (Mark X) x y) >>=
	(\newBoard -> case getWinner newBoard of
		Just winner -> roundEnd newBoard winner
		Nothing -> doTurnO newBoard)

doTurnO :: Board -> IO ()
doTurnO board =
	printBoard board >>
	askForCoords board (Turn O) >>=
	(\(x, y) -> return $ setCell board (Mark O) x y) >>=
	(\newBoard -> case getWinner newBoard of
		Just winner -> roundEnd newBoard winner
		Nothing -> doTurnX newBoard)

main :: IO ()
main = doTurnX ((Empty, Empty, Empty), (Empty, Empty, Empty), (Empty, Empty, Empty))
--main = putStrLn "Insert gameplay tutorial here" >> doTurnX ((Empty, Empty, Empty), (Empty, Empty, Empty), (Empty, Empty, Empty))
