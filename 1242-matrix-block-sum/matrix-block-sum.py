
class Solution:
    def matrixBlockSum(self, mat: list[list[int]], k: int) -> list[list[int]]:
        # return self.bruteforceSolution(mat, k)
        return self.prefixSumSolution(mat, k)

    def bruteforceSolution(self, mat, k):
        m = len(mat)
        n = len(mat[0])

        output = [[0 for _ in range(n)] for _ in range(m)]

        for r in range(m):
            for c in range(n):
                sumVal = 0
                for i in range(r-k, r+k+1):
                    for j in range(c-k, c+k+1):
                        if i >= 0 and i < m and j >= 0 and j < n:
                            sumVal += mat[i][j]
                output[r][c] = sumVal
        return output

    def prefixSumSolution(self, mat, k):
        m = len(mat)
        n = len(mat[0])

        output = [[0 for _ in range(n)] for _ in range(m)]
        prefixArr = [[0 for _ in range(n+1)] for _ in range(m+1)]

        for i in range(m):
            for j in range(n):
                prefixArr[i+1][j+1] = mat[i][j] + prefixArr[i+1][j] + prefixArr[i][j+1] - prefixArr[i][j]

        for i in range(m):
            for j in range(n):
                maxR = i+k+1
                maxC = j+k+1
                minC = j-k
                minR = i-k
                if maxR >= len(prefixArr):
                    maxR = len(prefixArr)-1
                if maxC >= len(prefixArr[0]):
                    maxC = len(prefixArr[0])-1
                if minC < 0:
                    minC = 0
                if minR < 0:
                    minR = 0

                output[i][j] = prefixArr[maxR][maxC] - prefixArr[maxR][minC] - prefixArr[minR][maxC]+prefixArr[minR][minC]
        return output

