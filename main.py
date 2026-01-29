import time #time module is used for time-related functions
import random #random module is used for generating random numbers

sentences= [
    "The quick brown fox jumps over the lazy dog.",
    "A journey of a thousand miles begins with a single step.",
    "To be or not to be, that is the question.",
]

def measure_accuracy(user_input, test_sentence):
     correct_chars = sum(1 for a, b in zip(user_input, test_sentence) if a == b)
     accuracy = (correct_chars / len(test_sentence)) * 100 if test_sentence else 0
     return accuracy


def typing_test():
     test_sentence = random.choice(sentences)
     print("Type the following sentence as fast as you can:")
     print(test_sentence)
     input("press enter when u r ready...")
     start_time = time.time()
     user_input = input("start typing: ")
     end_time= time.time()
     time_taken_in_sec = (end_time - start_time) / 360
     word_count = len(test_sentence.split(" "))

     print("results")
     print("time taken: " , (time_taken_in_sec) ,"sec")
     print("words types: " ,(word_count) ,"words")
     print("typing speed: " ,(word_count / time_taken_in_sec/360), "words per sec")
     acuracy = measure_accuracy(user_input, test_sentence)
     print("accuracy: " , acuracy , "%")
   
typing_test()