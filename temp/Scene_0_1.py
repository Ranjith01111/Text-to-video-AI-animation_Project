from manim import *

class Scene_0_1(Scene):
    def construct(self):
        # Visual Idea: Highlight middle element 5
        
        title = Text("Check Middle Element", font_size=40).to_edge(UP)
        squares = VGroup(*[Square(side_length=1) for _ in range(5)]).arrange(RIGHT, buff=0.1)
        numbers = VGroup(*[Text(str(n), font_size=36) for n in [1, 3, 5, 7, 9]])
        
        for i, square in enumerate(squares):
            numbers[i].move_to(square.get_center())
            
        array_group = VGroup(squares, numbers).move_to(ORIGIN)
        
        # Highlight middle (index 2, value 5)
        middle_square = squares[2]
        
        self.add(title, array_group)
        self.play(middle_square.animate.set_fill(YELLOW, opacity=0.5))
        self.play(Indicate(numbers[2], scale_factor=1.5))
        self.wait(4.33)