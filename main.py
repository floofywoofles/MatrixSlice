if __name__ == "__main__":
    matrix = [
        [1,2,3,4,5,6],
        [7,8,9,0,1,2],
        [9,4,1,2,3,5],
        [1,2,3,4,5,6],
        [1,2,3,4,5,6]
    ]

    startY = 1
    startX = 1
    endY = 4
    endX = 3

    out = []

    for i in range(startY, endY):
        out.append(matrix[i][startX:endX+1])
    
    print(out)