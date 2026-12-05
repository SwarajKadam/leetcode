class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        it = ''

        for i in digits:

            it+=str(i)
        it = int(it)

        it+=1

        it = str(it)
        li = []
        for i in it:
            li.append(int(i))
        return li
        