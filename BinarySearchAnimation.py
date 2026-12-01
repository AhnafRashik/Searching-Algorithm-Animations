from manim import *

CMP_FONT = "Bahnschrift SemiBold"

class BinarySearch(Scene):
    def construct(self):
        values = [2, 5, 8, 12, 16, 23, 38, 45, 56, 67, 78, 89, 99]
        #create sqaure
        cells = VGroup(*[Square(side_length=0.8, color=BLUE) for _ in values]).arrange(RIGHT, buff=0.0)
        self.add(cells)

        nums = VGroup()
        for i in range(len(values)):
            label = Text(str(values[i]), font_size=24, font="Arial", color=WHITE).move_to(cells[i].get_center())
            nums.add(label)
        self.add(nums)

        index = VGroup()
        for i in range(len(values)):
            idx = Text(str(i), font_size=20, color="GREY").next_to(cells[i], UP, buff=0.2)
            index.add(idx)

        boxes = VGroup()
        for i in range(len(values)):
            boxes.add(VGroup(cells[i], nums[i]))

        self.play(FadeIn(index))
        self.wait(2)

        def make_pointer(label, color, above=False):
            if above:
                pointer = Arrow(start=UP, end=DOWN, color=color, buff=0.1, tip_length=0.2).scale(0.35)
                text = Text(label, font_size=24, color=color).next_to(pointer, UP, buff=0.1)
            else:
                pointer = Arrow(start=DOWN, end=UP, color=color, buff=0.1, tip_length=0.2).scale(0.35)
                text = Text(label, font_size=24, color=color).next_to(pointer, DOWN, buff=0.1)
            return VGroup(pointer, text)

        low_pointer = make_pointer("Low", GRAY).next_to(cells[0], DOWN, buff=0.5)
        high_pointer = make_pointer("High", GRAY).next_to(cells[-1], DOWN, buff=0.5)
        mid_pointer = make_pointer("Mid", YELLOW, above=True).next_to(cells[len(values) // 2], UP, buff=0.5)

        self.play(FadeIn(low_pointer),
                  FadeIn(high_pointer),
                  FadeIn(mid_pointer))
        
        target = 2
        target_text = Text(f"Target: {target}", font_size=24, color=WHITE).to_edge(UR, buff=0.4).shift(DOWN * 0.4).shift(LEFT * 0.4)
        target_box = SurroundingRectangle(target_text, color=YELLOW, buff=0.15)
        self.play(FadeIn(target_text), Write(target_box))
        self.wait(1)
        self.play(Indicate(target_box))
        
        self.wait(1)
        
        
        low = 0
        high = len(values) - 1
        
        cmp_text = Text("", font_size=24, color=WHITE).to_edge(DOWN, buff=0.4)
        self.add(cmp_text)
        
        while (low <= high):
            
            mid = low + (high - low) // 2
            
            # 1. Move mid pointer and highlight the middle cell
            self.play(mid_pointer.animate.next_to(cells[mid], UP, buff = 0.5),
                      cells[mid].animate.set_fill(YELLOW, opacity=0.4),
                      run_time=0.6)    
            if (values[mid] == target):
                found_text = Text(f"{values[mid]} == {target}  Found!", font_size=28, font=CMP_FONT, weight=BOLD, color=GREEN).to_edge(DOWN, buff=0.4)
                self.play(
                    Transform(cmp_text, found_text),
                    cells[mid].animate.set_fill(GREEN, opacity=0.6)
                )
                self.play(Circumscribe(boxes[mid], color=GREEN))
                self.wait(1)
                break
            elif (values[mid] < target):
                
                new_text = Text(f"{values[mid]} < {target}  go right", font_size=30, font=CMP_FONT, weight=BOLD, color=BLUE_B).to_edge(DOWN, buff=0.4)
                self.play(Transform(cmp_text, new_text))
                self.wait(0.5)
                
                self.play(
                    boxes[low:mid+1].animate.set_opacity(0.25),
                    cells[mid].animate.set_fill(opacity=0),
                )
                low = mid + 1
                if low <= high:
                    self.play(low_pointer.animate.next_to(cells[low], DOWN, buff=0.5), run_time=0.6)

            # 4. Target is smaller -> discard right half and move high
            else:
                new_text = Text(f"{values[mid]} > {target}  go left", font_size=30, font=CMP_FONT, weight=BOLD, color=BLUE_B).to_edge(DOWN, buff=0.4)
                self.play(Transform(cmp_text, new_text))
                self.wait(0.5)

                self.play(
                    boxes[mid : high + 1].animate.set_opacity(0.25),
                    cells[mid].animate.set_fill(opacity=0),
                )
                high = mid - 1
                if low <= high:
                    self.play(high_pointer.animate.next_to(cells[high], DOWN, buff=0.5), run_time=0.6)

            self.wait(0.5)
            if low > high:
                not_found = Text(f"{target} not found", font_size=30, font=CMP_FONT, weight=BOLD, color=RED).to_edge(DOWN, buff=0.4)
                self.play(Transform(cmp_text, not_found))
                self.wait(1)
