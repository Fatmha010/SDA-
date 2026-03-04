# Legacy Code Implementation in Python
# class ComputeStatistics:
#
#     @staticmethod
#     def compute_stats(file):
#         total = 0
#         summation = 0
#         average = 0
#         minimum = 0
#         maximum = 0
#
#         try:
#             with open(file, "r") as f:
#                 line = f.readline().strip()
#                 first_line = int(line)
#                 minimum = first_line
#                 maximum = first_line
#
#                 while line:
#                     num = int(line)
#                     total += 1
#                     summation += num
#
#                     if minimum > num:
#                         minimum = num
#
#                     if maximum < num:
#                         maximum = num
#
#                     line = f.readline().strip()
#
#             print("Total =", total)
#             print("Summation =", summation)
#             print("Average =", round(summation / total))
#             print("Minimum =", minimum)
#             print("Maximum =", maximum)
#
#         except Exception as e:
#             print("Error:", e)
#
#
# # main
# ComputeStatistics.compute_stats("random_nums.txt")

# Refactored Code in Python
class ComputeStatistics:

    def __init__(self, file):
        self.file = file
        self.data = self.read_int()

    def read_int(self):
        data = []
        try:
            with open(self.file, "r") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        data.append(int(line))
        except Exception as e:
            print("Error:", e)
        return data

    def count(self):
        return len(self.data)

    def summation(self):
        return sum(self.data)

    def average(self):
        if len(self.data) == 0:
            return 0
        return sum(self.data) / len(self.data)

    def minimum(self):
        if len(self.data) == 0:
            return None
        return min(self.data)

    def maximum(self):
        if len(self.data) == 0:
            return None
        return max(self.data)


file = "random_nums.txt"

cs = ComputeStatistics(file)

print("Values:", cs.data)
print("Total:", cs.count())
print("Summation:", cs.summation())
print("Average:", cs.average())
print("Minimum:", cs.minimum())
print("Maximum:", cs.maximum())
