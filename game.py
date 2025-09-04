import pgzrun

TITLE = "Quiz game"
WIDTH = 870
HEIGHT = 650

marquee_box = Rect(0,0,880,80)
question_box = Rect(0,0,650,150)
ans_box1 = Rect(0,0,300,150)
ans_box2 = Rect(0,0,300,150)
ans_box3 = Rect(0,0,300,150)
ans_box4 = Rect(0,0,300,150)
score_box = Rect(0,0,150,50)
skip_box = Rect(0,0,150,330)
timer_box = Rect(0,0,150,150)

marquee_box.move_ip(0,0)
question_box.move_ip(20,100)
ans_box1.move_ip(20,270)
ans_box2.move_ip(370,270)
ans_box3.move_ip(20,450)
ans_box4.move_ip(370,450)
score_box.move_ip(700,50)
skip_box.move_ip(700,270)
timer_box.move_ip(700,100)


marquee_msg = ""
score = 0
timer = 10
is_game_over = False
question_file = "questions.txt"

ans_boxes = [ans_box1, ans_box2,ans_box3,ans_box4]
questions = []

question_count = 0
question_index = 0

def draw():
    global marquee_msg
    screen.clear()
    screen.fill("#ffc2d1")
    screen.draw.filled_rect(marquee_box,"#ffc2d1")
    screen.draw.filled_rect(question_box,"#da627d")
    screen.draw.filled_rect(score_box,"#fb6f92")
    screen.draw.filled_rect(timer_box,"#fb6f92")
    screen.draw.filled_rect(skip_box,"#ce4257")
    for ans_box in ans_boxes:
        screen.draw.filled_rect(ans_box,"#ff477e")
    






def update():
    pass






























pgzrun.go()




