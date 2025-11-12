# def merge_sort(arr):
#     if len(arr)>1:
#         mid=len(arr)//2
#         left=arr[:mid]
#         right=arr[mid:]
#         left=merge_sort(left)
#         right=merge_sort(right)
#         return merge(left,right)
#     else:
#         return arr
# def merge(left,right):
#     i,j=0,0
#     result=[]
#     while i<len(left) and j<len(right):
#         if left[i]<right[j]:
#             result.append(left[i])
#             i+=1
#         else:
#             result.append(right[j])
#             j+=1
#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result
# a=[5,9,1,4,2]
# b=merge_sort(a)
# print(b)

            
        
from tkinter import *
import time

# ---------------- DRAWING BARS ----------------
# def draw_bars(data, colors):
#     canvas.delete("all")
#     c_height = 300
#     c_width = 560
#     bar_width = c_width / len(data)

#     for i, value in enumerate(data):
#         x0 = i * bar_width
#         y0 = c_height - value
#         x1 = (i + 1) * bar_width
#         y1 = c_height

#         canvas.create_rectangle(x0, y0, x1, y1, fill=colors[i])
#         canvas.create_text(x0 + 2, y0, anchor=SW, text=str(value), fill="black")

#     root.update()
#     time.sleep(0.3)
def draw_bars(data, colors):
    canvas.delete("all")
    if not data:
        root.update()
        return

    # Canvas size
    c_height = int(canvas.cget("height"))
    c_width  = int(canvas.cget("width"))

    # Layout options
    top_pad = 10          # space at top
    bottom_pad = 10       # space at bottom
    min_bar_h = 2         # never render a bar shorter than this (visible)
    gap = 0               # set to 1 if you want small gaps between bars

    n = len(data)
    bar_width = max(1, (c_width - (n - 1) * gap) // max(1, n))  # avoid 0 width

    # Normalize values to [0..usable_height]
    vmin = min(data)
    vmax = max(data)
    usable_h = max(1, c_height - top_pad - bottom_pad)

    scaled = []
    if vmax == vmin:
        # all equal: draw mid-height bars
        h = max(min_bar_h, usable_h // 2)
        scaled = [h] * n
    else:
        # support negatives too: scale by (value - vmin) / (vmax - vmin)
        rng = vmax - vmin
        for v in data:
            h = int((v - vmin) * usable_h / rng)
            h = max(min_bar_h, h)
            scaled.append(h)

    # Draw bars
    x = 0
    for i, h in enumerate(scaled):
        x0 = x
        y0 = c_height - bottom_pad - h
        x1 = x0 + bar_width
        y1 = c_height - bottom_pad

        color = colors[i] if i < len(colors) else "lightgray"
        canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="")
        x += bar_width + gap

    # Draw labels only if few bars (to avoid clutter)
    if n <= 30:
        x = 0
        for i, h in enumerate(scaled):
            x0 = x
            y0 = c_height - bottom_pad - h
            canvas.create_text(x0 + 4, y0 - 2, anchor=SW, text=str(data[i]), fill="black", font=("Arial", 8))
            x += bar_width + gap

    root.update()
    time.sleep(0.5)  # faster default for larger inputs



# ---------------- MERGE SORT ----------------
def merge_sort(data, left, right):
    if left < right:
        mid = (left + right) // 2

        # Highlight current working section (yellow)
        draw_bars(data, ["yellow" if left <= i <= right else "lightgray" for i in range(len(data))])

        merge_sort(data, left, mid)
        merge_sort(data, mid + 1, right)

        merge(data, left, mid, right)


def merge(data, left, mid, right):
    left_part = data[left:mid + 1]
    right_part = data[mid + 1:right + 1]

    i = j = 0
    k = left

    while i < len(left_part) and j < len(right_part):
        if left_part[i] < right_part[j]:
            data[k] = left_part[i]
            i += 1
        else:
            data[k] = right_part[j]
            j += 1
        k += 1

        draw_bars(data, ["green" if left <= x <= right else "lightgray" for x in range(len(data))])

    while i < len(left_part):
        data[k] = left_part[i]
        i += 1
        k += 1
        draw_bars(data, ["green" if left <= x <= right else "lightgray" for x in range(len(data))])

    while j < len(right_part):
        data[k] = right_part[j]
        j += 1
        k += 1
        draw_bars(data, ["green" if left <= x <= right else "lightgray" for x in range(len(data))])


# ---------------- HANDLE USER INPUT ----------------
def start_sort():
    user_text = entry.get()

    if user_text.strip() == "":
        return

    try:
        data = list(map(int, user_text.split()))
    except:
        result_label.config(text="Invalid input! Enter numbers only.")
        return

    result_label.config(text="Sorting...")

    draw_bars(data, ["lightgray"] * len(data))
    merge_sort(data, 0, len(data) - 1)
    draw_bars(data, ["blue"] * len(data))

    result_label.config(text="Done!")


# ---------------- UI SETUP ----------------
root = Tk()
root.title("Merge Sort Visualizer")
root.geometry("600x500")

canvas = Canvas(root, width=560, height=300, bg="white")
canvas.pack(pady=20)

Label(root, text="Enter numbers separated by spaces:", font=("Arial", 12)).pack()

entry = Entry(root, font=("Arial", 14), width=40)
entry.pack(pady=10)

Button(root, text="Start Merge Sort", command=start_sort, font=("Arial", 12)).pack(pady=10)

result_label = Label(root, text="", font=("Arial", 12))
result_label.pack()

root.mainloop()
    