from manim import *

class Scene_0_0(Scene):
    def construct(self):
        # Visual Idea: Show sorted list [1, 3, 5, 7, 9]
        
        title = Text("Binary Search", font_size=40).to_edge(UP)
        squares = VGroup(*[Square(side_length=1) for _ in range(5)]).arrange(RIGHT, buff=0.1)
        numbers = VGroup(*[Text(str(n), font_size=36) for n in [1, 3, 5, 7, 9]])
        
        for i, square in enumerate(squares):
            numbers[i].move_to(square.get_center())
            
        array_group = VGroup(squares, numbers).move_to(ORIGIN)
        
        self.play(Write(title))
        self.play(Create(squares), Write(numbers))
        self.wait(4.64)