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

    marquee_msg = f"Welcome to the quiz game...You are at Q{question_index}/{question_count}"
    screen.draw.textbox(marquee_msg,marquee_box,color = "#b23a48")
    screen.draw.textbox(str(timer),timer_box,color = "#fcd5ce",shadow = (0.5,0.5),scolor = "#f8edeb")
    screen.draw.textbox(f"score:{score}",score_box, color = "#fcd5ce")
    screen.draw.textbox("Skip",skip_box,color = "#f5cac3",angle = -90)
    screen.draw.textbox(question[0],question_box,color = "#fcb9b2",shadow = (0.5,0.5),scolor = "#f8edeb")
    index = 1
    for ans_box in ans_boxes:
          screen.draw.textbox(question[index],ans_box,color = "#f8edeb")
          index +=1
          
        

    
    def update():
      move_marquee()


def move_marquee():
    marquee_box.x = marquee_box.x - 2
    if marquee_box.right < 0:
        marquee_box.left = WIDTH

def read_question_file():
    global question_count,questions
    q_file = open(question_file,"r")
    for question in q_file:
        questions.append(question)
        question_count +=1
    q_file.close()

def read_next_question():
    global question_index
    question_index = question_index+1
    return questions.pop(0).split(",")


def on_mouse_down(pos):
    index = 1 
    for ans_box in ans_boxes:
        if ans_box.collidepoint(pos):
            if index == int(question[5]):
                correct_answer()

            else:
                game_over()

        index+=1
    if skip_box.collidepoint(pos):
        skip_question()

def correct_answer():
    global score, question, timer, questions
    score +=1
    if questions:
        question = read_next_question()
        timer = 10
    else:
        game_over()

def game_over():
    global is_game_over, timer, question
    msg = f"Game over, You have got {score} questions correct!"
    question = [msg,"-","-","-","-",5]
    timer = 0
    is_game_over = True

def skip_question():
    global questions, is_game_over, timer
    if questions and not is_game_over:
        question = read_next_question()
        timer = 10
    else:
        game_over()

def update_timer():
    global timer
    if timer:
        timer -=1
    else:
        game_over()

        

read_question_file()
question = read_next_question()
clock.schedule_interval(update_timer,1)
pgzrun.go()




