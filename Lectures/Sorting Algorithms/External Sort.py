# =========================================
# EXTERNAL SORT
# =========================================
#
# IDEA:
# External Sort is used when the data is too large to fit into main memory (RAM).
#
# 核心思想：
# 当数据量太大，无法一次全部放进内存时，
# 就要用 External Sort。
#
# Instead of sorting everything in memory,
# we sort the data in smaller chunks, store them on disk,
# and then merge them.
#
# 它不是一次在内存里排完整个数组，
# 而是：
# 1. 分块读入
# 2. 每块单独排序
# 3. 写回磁盘
# 4. 最后多路合并
#
# -----------------------------------------
# WHY "EXTERNAL"?
# -----------------------------------------
# Because the algorithm relies on external storage
# such as disk / SSD, not only internal memory.
#
# 因为它依赖外部存储（磁盘/SSD），
# 不只是依赖 RAM。
#
# -----------------------------------------
# MAIN STEPS
# -----------------------------------------
# 1. Divide the large file into smaller chunks that fit in memory
# 2. Sort each chunk in memory
# 3. Write each sorted chunk back to disk
# 4. Merge all sorted chunks into one final sorted file
#
# 这四步非常重要，考试常考。
#
# -----------------------------------------
# PHASE 1: CREATE SORTED RUNS
# -----------------------------------------
# Read a portion of the file that fits into memory,
# sort it using an internal sorting algorithm
# (like Quick Sort / Merge Sort / Tim Sort),
# then write it back as a sorted run.
#
# 读一小块 -> 内存排序 -> 写回磁盘
#
# These sorted chunks are often called "runs".
#
# -----------------------------------------
# PHASE 2: MERGE THE RUNS
# -----------------------------------------
# After we have many sorted runs on disk,
# we merge them together.
#
# 当磁盘上已经有很多排好序的小段（runs）后，
# 再把它们合并成一个完整有序文件。
#
# Usually this is done with k-way merge.
#
# 通常使用 k-way merge（多路合并）。
#
# -----------------------------------------
# K-WAY MERGE
# -----------------------------------------
# If we have k sorted files/runs,
# we take the smallest current element among them,
# write it to output, then continue.
#
# 如果有 k 个已排序 run，
# 每次取当前最小的那个写到输出文件里。
#
# A min-heap is often used to make this efficient.
#
# 常用 min-heap 来高效找到当前最小值。
#
# -----------------------------------------
# COMMON EXAMPLE
# -----------------------------------------
# Suppose we have a 100 GB file,
# but RAM can only hold 1 GB.
#
# Then:
# - read 1 GB
# - sort it
# - write it back
# - repeat until all chunks are processed
# - finally merge all sorted chunks
#
# 例如：
# 文件 100GB，内存只能装 1GB，
# 那就每次处理 1GB，最后再合并。
#
# -----------------------------------------
# TIME / COST IDEA
# -----------------------------------------
# In external sorting, disk I/O cost is very important.
#
# 在 External Sort 中，
# 关键不只是比较次数，
# 更重要的是磁盘读写次数（I/O cost）。
#
# So the goal is often:
# - reduce number of passes over data
# - reduce disk reads/writes
#
# -----------------------------------------
# MOST COMMON EXTERNAL SORT
# -----------------------------------------
# External Merge Sort
#
# This is the standard method:
# 1. create sorted runs
# 2. merge runs repeatedly
#
# 最常见的 External Sort 就是 External Merge Sort。
#
# -----------------------------------------
# ADVANTAGES
# -----------------------------------------
# 1. Can handle very large datasets
# 2. Works when data does not fit in RAM
# 3. Practical for databases / big files / data systems
#
# -----------------------------------------
# DISADVANTAGES
# -----------------------------------------
# 1. Disk I/O is slow compared to RAM
# 2. More complicated than internal sorting
# 3. Performance depends a lot on storage and merge strategy
#
# -----------------------------------------
# TIME COMPLEXITY (HIGH-LEVEL)
# -----------------------------------------
# Internal sorting of each run:
# depends on the in-memory sorting algorithm
#
# Merging:
# often O(n log k)
# where:
# n = total number of elements
# k = number of runs being merged
#
# But in practice, I/O cost is usually the main concern.
#
# -----------------------------------------
# STABLE?
# -----------------------------------------
# Usually external merge sort can be stable
# if the merge procedure is stable.
#
# 一般来说，如果 merge 是稳定的，
# 那么 external merge sort 也可以是稳定的。
#
# -----------------------------------------
# EXAM KEYWORDS
# -----------------------------------------
# External Sort
# External Merge Sort
# Runs
# K-way merge
# Min-heap
# Disk I/O
#
# -----------------------------------------
# ONE-LINE EXAM DEFINITION
# -----------------------------------------
# External Sort is a sorting method used for data too large to fit in memory,
# typically by sorting chunks separately and then merging them.
#
# 当数据太大无法放进内存时，
# External Sort 会先分块排序，再把这些有序块合并。