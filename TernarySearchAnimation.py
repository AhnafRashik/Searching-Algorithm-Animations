from manim import *

CMP_FONT = "Bahnschrift SemiBold"

            
class TernarySearch(Scene):
    def construct(self):
        values = list(range(1, 32))
        #create sqaure
        cells = VGroup(*[Square(side_length=0.42, color=BLUE) for _ in values]).arrange(RIGHT, buff=0.0)
        self.add(cells)

        nums = VGroup()
        for i in range(len(values)):
            label = Text(str(values[i]), font_size=14, font="Arial", color=WHITE).move_to(cells[i].get_center())
            nums.add(label)
        self.add(nums)

        index = VGroup()
        for i in range(len(values)):
            idx = Text(str(i), font_size=11, color="GREY").next_to(cells[i], UP, buff=0.2)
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
        mid1_pointer = make_pointer("Mid1", YELLOW, above=True).next_to(cells[len(values) // 3], UP, buff=0.5)
        mid2_pointer = make_pointer("Mid2", ORANGE, above=True).next_to(cells[2 * len(values) // 3], UP, buff=0.5)

        self.play(FadeIn(low_pointer),
                  FadeIn(high_pointer),
                  FadeIn(mid1_pointer),
                  FadeIn(mid2_pointer))

        target = 30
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

            mid1 = low + (high - low) // 3
            mid2 = high - (high - low) // 3

            # 1. Move mid1 / mid2 pointers and highlight both middle cells
            highlight_anims = [mid1_pointer.animate.next_to(cells[mid1], UP, buff = 0.5),
                                mid2_pointer.animate.next_to(cells[mid2], UP, buff = 0.5),
                                cells[mid1].animate.set_fill(YELLOW, opacity=0.4)]
            if mid2 != mid1:
                highlight_anims.append(cells[mid2].animate.set_fill(ORANGE, opacity=0.4))
            self.play(*highlight_anims, run_time=0.6)
            if (values[mid1] == target):
                found_text = Text(f"{values[mid1]} == {target}  Found!", font_size=28, font=CMP_FONT, weight=BOLD, color=GREEN).to_edge(DOWN, buff=0.4)
                self.play(
                    Transform(cmp_text, found_text),
                    cells[mid1].animate.set_fill(GREEN, opacity=0.6)
                )
                self.play(Circumscribe(boxes[mid1], color=GREEN))
                self.wait(1)
                break
            elif (values[mid2] == target):
                found_text = Text(f"{values[mid2]} == {target}  Found!", font_size=28, font=CMP_FONT, weight=BOLD, color=GREEN).to_edge(DOWN, buff=0.4)
                self.play(
                    Transform(cmp_text, found_text),
                    cells[mid2].animate.set_fill(GREEN, opacity=0.6)
                )
                self.play(Circumscribe(boxes[mid2], color=GREEN))
                self.wait(1)
                break
            elif (target < values[mid1]):

                new_text = Text(f"{target} < {values[mid1]}  go left (1st third)", font_size=28, font=CMP_FONT, weight=BOLD, color=BLUE_B).to_edge(DOWN, buff=0.4)
                self.play(Transform(cmp_text, new_text))
                self.wait(0.5)

                ungray_anims = [boxes[mid1:high+1].animate.set_opacity(0.25),
                                cells[mid1].animate.set_fill(opacity=0)]
                if mid2 != mid1:
                    ungray_anims.append(cells[mid2].animate.set_fill(opacity=0))
                self.play(*ungray_anims)
                high = mid1 - 1
                if low <= high:
                    self.play(high_pointer.animate.next_to(cells[high], DOWN, buff=0.5), run_time=0.6)

            # 4. Target is bigger than mid2 -> discard left two-thirds and move low
            elif (target > values[mid2]):
                new_text = Text(f"{target} > {values[mid2]}  go right (3rd third)", font_size=28, font=CMP_FONT, weight=BOLD, color=BLUE_B).to_edge(DOWN, buff=0.4)
                self.play(Transform(cmp_text, new_text))
                self.wait(0.5)

                ungray_anims = [boxes[low:mid2+1].animate.set_opacity(0.25),
                                cells[mid1].animate.set_fill(opacity=0)]
                if mid2 != mid1:
                    ungray_anims.append(cells[mid2].animate.set_fill(opacity=0))
                self.play(*ungray_anims)
                low = mid2 + 1
                if low <= high:
                    self.play(low_pointer.animate.next_to(cells[low], DOWN, buff=0.5), run_time=0.6)

            # 5. Target is between mid1 and mid2 -> discard both outer thirds, search the middle
            else:
                new_text = Text(f"{values[mid1]} < {target} < {values[mid2]}  go middle (2nd third)", font_size=26, font=CMP_FONT, weight=BOLD, color=BLUE_B).to_edge(DOWN, buff=0.4)
                self.play(Transform(cmp_text, new_text))
                self.wait(0.5)

                ungray_anims = [boxes[low:mid1+1].animate.set_opacity(0.25),
                                boxes[mid2:high+1].animate.set_opacity(0.25),
                                cells[mid1].animate.set_fill(opacity=0)]
                if mid2 != mid1:
                    ungray_anims.append(cells[mid2].animate.set_fill(opacity=0))
                self.play(*ungray_anims)
                low = mid1 + 1
                high = mid2 - 1
                if low <= high:
                    self.play(low_pointer.animate.next_to(cells[low], DOWN, buff=0.5),
                              high_pointer.animate.next_to(cells[high], DOWN, buff=0.5),
                              run_time=0.6)

            self.wait(0.5)
            if low > high:
                not_found = Text(f"{target} not found", font_size=30, font=CMP_FONT, weight=BOLD, color=RED).to_edge(DOWN, buff=0.4)
                self.play(Transform(cmp_text, not_found))
                self.wait(1)
