class Movements:
    def __init__(self, list_segments):
        self.snake_body = list_segments
        
    
    def body_movements(self):
        for segment_index in range (len(self.snake_body)-1, 1, -1):
            next_position = self.snake_body[segment_index-1].pos()
            self.snake_body[segment_index].goto(next_position)

    def go_right(self):
        self.body_movements
        self.snake_body[0].setheading(0)
        self.snake_body[0].forward(20)

    def go_left(self):
        self.body_movements
        self.snake_body[0].setheading(180)
        self.snake_body[0].forward(20)

    def go_up(self):
        self.body_movements
        self.snake_body[0].setheading(90)
        self.snake_body[0].forward(20)

    def go_down(self):
        self.body_movements
        self.snake_body[0].setheading(270)
        self.snake_body[0].forward(20)

    
