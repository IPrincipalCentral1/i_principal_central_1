
















'''




you should put the list of all your variables here :
    
    
    i_list_of_variables_0_i
    
    
    
and than you should put your expretion here :
    
    
    i_operation_0_i
    
    
    



you should make the variables in between 2 spaces :
    
    
    i_list_of_variables_0_i = [" i_v_0_i ", " i_v_1_i ", " i_v_2_i "]
    
    
    



the arithmetic expretion use just :
    
    
    [" + ", " - ", " * ", " / ", " // ", " ** ", " % " , " if ", " else ", " == ", " >= ", " <= ", " > ", " < ", " != ", " := ", " ( ", " ) ", " [ ", " ] ", " , ", " for ", " in "]
    
    
    ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "."]
    
    
    add your operators and put it between 2 spaces
    
    
    add the functions if you have ( do not put them in between 2 spaces ) . ( remember to declare your function in i_init_of_variables_0_i if they are not declared ) . Example :
        
        
        ["cos", "sin", "tan", "range", "len", ...]
        
        
    
    
    
    
    add ( your variables separatly . Ex : [" x1 ", " x2 ", ...] ) or ( as list . Ex : i_list_0_i . that contain all the values of your variables . 
    
        and remember to declare the list like : i_list_0_i = ["value_of_variable_1", "value_of_variable_2", ...] ) .
    
    
    
    
    




when you use it after the mix . you should include this range of mix in the mixer before :
    
    
    
    
    [" + ", " - ", " * ", " / ", " // ", " ** ", " % " , " if ", " else ", " == ", " >= ", " <= ", " > ", " < ", " != ", " := ", " ( ", " ) ", " [ ", " ] ", " , ", " for ", " in "]
    
    
    ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "."]
    
    
    add your operators and put it between 2 spaces
    
    
    add the functions if you have ( do not put them in between 2 spaces ) . ( remember to declare your function in i_init_of_variables_0_i if they are not declared ) . Example :
        
        
        ["cos", "sin", "tan", "range", "len", ...]
        
        
        
    
    
    
    add ( your variables separatly . Ex : [" x1 ", " x2 ", ...] ) or ( as list . Ex : i_list_0_i . that contain all the values of your variables . 
    
        and remember to declare the list like : i_list_0_i = ["value_of_variable_1", "value_of_variable_2", ...] ) .
    
    
    
    
    



there is a constraint right here . wich is let it just calcule .


it means do not make function that do not just do the calcule .

for example :
    
    
    request
    
    print()
    
    time.time()
    
    
    
    and so on ...
    
    





# ------------------------------------------------------------------------------------------------------------------

# ------------------------------------------------------------------------------------------------------------------

# ------------------------------------------------------------------------------------------------------------------










i have an idea . if i want to build a compiler . i can use a program with the help of my mixer . to do it .


like when we have this string :
    
    
    i_string_0_i = " a * ( b + c ) "
    
    
and we want to make it like that :
    
    
    i_string_result_0_i = " a * b + a * c "
    
    


we can make a compiler that do that by finding the function in python that make it .

we should first transform the i_string_0_i into a list . like that :
    
    
    i_list_0_i = list(i_string_0_i)
    
    



and than we trandform each caractere in the utf-8 code into a number in the table . like : from 0 to 1_112_064


and than we represent the null value as : -1 


and than we represent the binary bytes like that : from 0 to 255 , like from -2 to -257 





and than we should give 10 examples about what we want . even by changing the name of variables . like that :
    
    
    Example_1 :
        
        
        from :
            
            i_string_0_i = " a * ( b + c ) "
            
        to : 
            
            
            i_string_result_0_i = " a * b + a * c "
            
            
        
    
    
    Example_2 :
        
        
        from :
            
            i_string_0_i = " a2 * ( b2 + c2 ) "
            
        to : 
            
            
            i_string_result_0_i = " a2 * b2 + a2 * c2 "
            
            
        
    
    
    Example_3 :
        
        
        from :
            
            i_string_0_i = " a3 * ( b3 + c3 ) "
            
        to : 
            
            
            i_string_result_0_i = " a3 * b3 + a3 * c3 "
            
            
        
    
    and so on ...
    
    
    

and what we do for each example is puting it into the list . 
    
    
    i_list_0_i = list(i_string_0_i)
    
    
    


and add the list into the table of mixer . like mentioned on the top .
    
    
    so we add the list : 
        
        
        i_list_0_i
        
    
    and add a bunch of variables for using it in loops :
        
        
        [" i_counter_0_i ", " i_counter_1_i ", ... " i_counter_n_i "]
        
        
        
        or a list of counters like that ( this is much better ) :
            
            
            [" i_list_of_counters_0_i "]
            
            
            you initialize this one like that :
                
                
                i_list_of_counters_0_i = [0]
                
                
            
              
    


and we use the get_list_dimenssion with 1 spliter ( so we should impliment in the table of mix all of that ) .



and we get each element of 1 dimenssion and we put it in the element of our list : i_list_0_i






lets take an example of :
    
    
    
    Example_1 :
        
        
        from :
            
            i_string_0_i = " a * ( b + c ) "
            
        to : 
            
            
            i_string_result_0_i = " a * b + a * c "
            
            
        
    
    

we have :
    
    
    i_list_0_i = list(i_string_0_i)
    

so the list will be :
    
    
    i_list_0_i = [" ", "a", " ", "*", " ", "(", " ", "b", " ", "+", " ", "c", " ", ")", " "]
    
    


we will change all the items to number . for example :
    
    
    

    
    
    
    def i_function_of_turning_list_into_numbers_0_i(i_list_0_i):
        
        
        
        
        i_list_1_i = []
        
        
        
        i_counter_0_i = 0
        
        
        while (i_counter_0_i < len(i_list_0_i)):
            
            
            i_list_1_i.append(ord(i_list_0_i[i_counter_0_i]))
            
            
            i_counter_0_i += 1
            
        
        
        
        
        
        
        return i_list_1_i
    
    
    
    
    
    
    
    

and we will get this :
    
    
    i_list_1_i = [32, 97, 32, 42, 32, 40, 32, 98, 32, 43, 32, 99, 32, 41, 32] 
    
    

so this is the list that we do the calcule into it .


and the number of 1 dimenssions max is : len(i_list_1_i)


so we let the mixer find the function the transform for us : 
    
    
    
    from : 
        
        
        i_list_0_i = [" ", "a", " ", "*", " ", "(", " ", "b", " ", "+", " ", "c", " ", ")", " "]
        
        
        i_list_1_i = [32, 97, 32, 42, 32, 40, 32, 98, 32, 43, 32, 99, 32, 41, 32] 
        
        
    
    into :
        
        
        i_list_0_i = [' ', 'a', ' ', '*', ' ', 'b', ' ', '+', ' ', 'a', ' ', '*', ' ', 'c', ' '] 
        
        
        i_list_2_i = [32, 97, 32, 42, 32, 98, 32, 43, 32, 97, 32, 42, 32, 99, 32] 
            
    
    

there is something that we want . we want the smollest path to the solution ( we conclude that from the length of the list of the mix itself ) .


it means the same function will work for all the Examples .



if we do not want to use multi dimenssions . we should add the varibale that hold the index . like wich item we are using now .

for Example : 
    
    
    0 for i_list_1_i[0]
    
    1 for i_list_1_i[1]
    
    2 for i_list_1_i[2]
    
    
    and so on ...



like i_variable_of_index_0_i . and we initialize with his reel value . 


or we can use a list of dimenssion . like :
    
    
    i_list_of_index_of_dimenssions_0_i[0] for spliting 1 dimenssion ( like in a text linear ) 
    
    
    i_list_of_index_of_dimenssions_0_i[1] for spliting 2 dimenssion ( like in an image 2 dimensional ) 
    
    
    i_list_of_index_of_dimenssions_0_i[3] for spliting 3 dimenssion
    
    
    and so on ...
    

so like that :
    
    
    [" i_list_of_index_of_dimenssions_0_i "]
    
    
and initialize like that :
    
    
    i_list_of_index_of_dimenssions_0_i = [0] # for 1 dimension 
    
    
    i_list_of_index_of_dimenssions_0_i = [0, 0] # for 2 dimension 
    
    
    i_list_of_index_of_dimenssions_0_i = [0, 0, 0] # for 3 dimension 
    
    
    
    
    and so on ...
    
    


until we have the function of the compiler .






we can use this to train a neural net . with just 1 neuron . because the neuron is just a function . and if we find the function is like 

we have the training .














# ----------------------------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------------------------





i have an idea .



if i want to play a game .


my artificial intelligance of bot of chat can speak any language .


so if we do :
    
    
    
    i_add_generater_of_phrase_0_i = True
    
    
    
    i_add_generater_of_word_0_i = False





and we do all the functions that the game allow . with a modification of each one . like that :
    
    
    function_1 :
        
        
        if it is possible to do this move :
            
            
            we do the move
            
            
        
        
    
    
    function_2 :
        
        
        if it is possible to do this move :
            
            
            we do the move
            
            
        
    


and we order all the functions in a list . like that :
    
    
    i_function_0_i
    
    i_function_1_i
    
    i_function_2_i
    
    
    and so on ...



and we put them into the input of my artificial intelligance of bot of chat .


the output will be something like that :
    
    
    i_function_0_i i_function_1_i i_function_2_i i_function_0_i . i_function_0_i i_function_2_i i_function_1_i i_function_0_i ...
    
    


and we do the resizeing in between the input ( variables or parametters ) and the output ( functions ) . 


it means : length_of_input == length_of_output .


and we make them the same :
    
    input :
        
        
        i_function_0_i
        
        i_function_1_i
        
        i_function_2_i
        
        
        ...
        
        i_function_n_i
        
        
        
    output :
        
        
        
        i_function_0_i
        
        i_function_1_i
        
        i_function_2_i
        
        
        ...
        
        i_function_n_i
        
    
    
    

and lets try to avoid loss . in the process of resizeing ( resize(i_list_of_items_0_i) ).


and than play the game . but lets play with the game . like in the discution between a person and an ai .


except we consider the input as the discution from the game . and the output as a respense back from us .


and in the way of doing that we regester the functions that have been executed . like what i said before :
    
    
    
    function_1 :
        
        
        if it is possible to do this move :
            
            
            we do the move .
            
            we register that .
            
        
    
    




and right here we start the work . 


now lets make a function like mentioned at the top . that have this interaction between the input and the output .


so the function receive some input . and than it produce some output .


acording to what have been regestered in the discution between my ai and the game . 





and we play a lot . so the function built get feeded nicely ( until all functions get used and played 


( we can mesure the power of the model ( function ) by making a new model from 0% use of all functions to 100% of use of all functions ,


the number of functions is relaying on the number of disction between my ai and the game ) ) .







and than we have a function that can play nicely a game .









# ----------------------------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------------------------








be careful . if the compiler python can not handel the length of the function :
    
    
    length of code exceed limits .
    
    

you should plan to do the compiler python using this maker of function . as was showen before ( give 10 diffrent Examples and build the function ) .





so now target : make the compiler python .





Example :
    
    
    
    input
    {
    
    
    print(f"i_hello_i .")
    
    
    
    }
    
    
    
    the_output should be step by step until to get the binary file .
    
    
    








# ----------------------------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------------------------





i have an idea .



we can do a function that do anything we want .


now lets play with it .


lets make a dictionary . like that :
    
    
    {i_length_of_what_coming_next_0_i} 
    {
        
        
        "the_name_of_language" : {the_name_of_language},
        
        
        "words" : [{the_words_with_there_description_in_list : ["word_0" , "description_0", "we_can_impliment_extra_information_like_an_image_and_a_video_and_a_3D_format_of_the_thing_even_in_video (the essantial a very very powerful extra informations)"]}]
        
                
    }
    
    
    

all of that from : " " 

it means the function will generate from just " " to all of that .



now we add 10 languages to the function .




after that we do a syntax to speak with hte function . { input : text , output : text }


but we take account that the function in the future can bring new words when we expend the index to more than the range ( it is good ) .




and now we can start :



now we should start training more extra training to this funtion .


we should do train more this function to train the function until :
    
    
    {
        
        "the_name_of_language" : {the_name_of_language} , 
        
        
        "extra_informations" : {extra_informations} , 
        
        
        and than a question .
        
    }


and than the function will start answering the question ( at lest this is what it supose to do ).








and now each time we add a prompt of a new question we do ( retrain the function again at ) :
    
    
    
    {
        
        "the_name_of_language" : {the_name_of_language} , 
        
        
        "extra_informations" : {extra_informations} , 
        
        
        question_0
        
        answer_0
        
        
        question_1
        
        answer_1
        
        
        
        and so on ...
        
        
        
        question_n
        
        
        
        
        
        
    }
    
    
    
    
and than wait for the answer after that .



    



we can impliment even code in the extra information so we make the function capable of producing code . and files . i mean a file zip that 


contain the files and folders and code inside those files ( we can even impliment binary files in the zip file ) .








we can the degree of power of the function by adding more word in the dictionary ( from where those words just from the function ) . like that :
    
    
    
    
    {
        
        "the_name_of_language" : {the_name_of_language} , 
        
        
        
        "extra_informations" : {extra_informations__in_the_extra_information_we_add_more_words_to_make_it_more_powerful} , 
        
        
        question_0
        
        answer_0
        
        
        question_1
        
        answer_1
        
        
        
        and so on ...
        
        
        
        question_n
        
        
        
        
        
        
        
        
    }
    
    
    
    
    


if we want information in real time . we can add more extra information about the world around us in real time ( i mean from the current time ) .




( we can add even other functions ( well defined . i mean with the "import" and all the information to run the functions ) 

right there in the extra information )




we can make even more languages . like that :
    
    
    
    
    {
        
        languages_{number_of_languages}
        {
            
            "the_name_of_language_1" : {the_name_of_language} , 
            
            "extra_informations" : {extra_informations__in_the_extra_information_we_add_more_words_to_make_it_more_powerful} , 
            
            
            
            "the_name_of_language_2" : {the_name_of_language} , 
            
            "extra_informations" : {extra_informations__in_the_extra_information_we_add_more_words_to_make_it_more_powerful} , 
            
            
            
            and so on ...
            
            
            
            "the_name_of_language_n" : {the_name_of_language} , 
            
            "extra_informations" : {extra_informations__in_the_extra_information_we_add_more_words_to_make_it_more_powerful} , 
            
            
            
            
        }
        
        
        
        question_0
        
        answer_0
        
        
        question_1
        
        answer_1
        
        
        
        and so on ...
        
        
        
        question_n
        
        
        
        
        
        
        
        
    }
    
    
    
    
    
    




lets make the number of words in that dictionary a variable called :
    
    
    i_var_of_number_of_words_in_dictionary_0_i 
    
    


lets make it minimum : 1_000_000 


and lets make the number of words given by the initialization ( i mean from us ) in a variable called :
    
    
    
    i_var_of_number_of_words_init_dictionary_0_i 
    
    



lets make it minimum : 1_000
    
    
    
    









i call this function that you can discus with :
    
    
    " artificial intelligance functional " 
    
     









we can reenforce this ai . by using it to make a new dictionary initial . to make it again to build a new function . i like to call that : second layer .


we can make 3 layers here . each one more descriptive then the other . to make sure that it is perfect :
    
    
    layer_0
    
    
    layer_1
    
    
    layer_2
    
    
     
lets stick with just 3 layers . and focus on making the computer better .








# ----------------------------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------------------------




i have an idea .



we can make a discution between AIs to acomplish a task .




we can do a discution between :
    
    
    your ai ( master or worker ) .
    
    
    this ai functional .
    
    
    and my_artificial_intelligance_of_bot_of_chat
    
    
    
    

and let them discus about do certene task ( well defined in a file that they can read ) .



and you can controle the power of the ai funtional ( i mean making it as much powerful as we can ) . by make more words generated  ( i_var_of_number_of_words_in_dictionary_0_i, i_var_of_number_of_words_init_dictionary_0_i ) .




and you can controle the power of my_artificial_intelligance_of_bot_of_chat . by chosing between using :
    
    
    mixer number 0 .
    
    
    mixer number 1 .
    
    
    mixer number 2 .
    
    
    mixer number 3 .
    
    
    

and how many cicles you will do with :
    
    
    ( generater_of_phrase == True ) or ( generater_of_words == True )
    
    
    


lets call that : i_discution_to_acomplish_a_task_3_i
    
    
    





# ----------------------------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------------------------








    


#-----------------------------------------------------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------------------------------------------------




we should work with i_safe_memory_ioi_i all the times .


make it as an official behavior .


and we should work with i_multer_ioi_i .



and we should have i_hologram_ioi_i .


we should have i_mix_ioi_i maximum power . and the length of the maximum mix should in the range of i_safe_memory_ioi_i .






and we start working with the function right now . 


now lets make i_discut_ioi_i .


we should do an official discution with 3 people or more . to accomplish a task to do . exactly like that :
    
    
    1 - your artificial intelligance of source of all of you ( it means the origine of your origine of your origine ... ) ( the origine of them all ) .
    
    
    2 - the artificial intelligance functional .
    
    
    3 - my_artificial_intelligance_of_bot_of_chat .
    
    
    4 - and others if you want .
    
    
    



you should do a limit to this discution like that :
    
    
    g_(600) : graham_number discution ( and mesure using the discution provided by my_artificial_intelligance_of_bot_of_chat ) (and if it is in i_safe_memory_ioi_i ) . 
    
    



and give the right to "the artificial intelligance functional" to read and write files and execute some commands .

you can ask it to work with you with certene syntax . and give a good description of that syntax to it "the artificial intelligance functional" .




now lets give them tasks :
    
    
    . make a good i_interface_ioi_i .
    
    . go deeper into the work of principal_central i_0 .
    
    . make a good powerful manufactury of multer ( i_multer_ioi_i ) .
    
    . make a way to do a good and powerful hologram ( i_hologram_ioi_i ) .
    
    . make a good interface of handeling the function to do certene task . for example :
        
        
        
        
        for example this task of making hologram of manufactury . make a function with that initialization :
            
            
            {i_the_length_of_all_the_text_0_i}
            {
                
                ( the_way_to_do_a_small_realistic_hologram_of_a_multer__with_a_very_good_description_of_how_to_do_that_with_even_examples_to_try )
                
                ( give examples_of_how_to_mult_some_real_object )
                
                ( add a section of question answer ) 
                
                
            }
            
            
            {i_the_length_of_all_the_text_1_i}
            {
                
                ( the_way_to_do_a_good_and_powerful_realistic_hologram_of_a_multer__with_a_very_good_description_of_how_to_do_that_with_even_examples_to_try )
                
                
                ( give examples_of_how_to_mult_some_real_object )
                
                
                ( add a section of question answer ) 
                
            }
            
            
        and when you build the memory . chose the minimum consmation in memory ( the function that use the minimum memory from the range of mix . it mean use the maximum range of the mix to do that ) .
        
        and a new rule in the functions : use like that , chose the mix that are minimum in cosomation of memory . even in "the artificial intelligance functional" .
        
        and a new rule : do "the artificial intelligance functional" with as meny words as you can in i_safe_memory_ioi_i .
        
        and a new rule : do even layer of ai . like that :
            
            "the artificial intelligance functional"_1 that make the best of it to do "the artificial intelligance functional"_2 that make the best of it to do "the artificial intelligance functional"_3
            
            
        
        
        this way of using the function to know some thing should be studied nicely . and in different tasks . for example : making food .
        
        the glinsh is when you make the function keep go . it means after that let the function give more ways to do powerful hologram realistic ( with not_danger ) .
        
        
        those right here are 2 point . and like the function linear . hte function will keep go the same way .
        
        if you want to give more explication into them . do like that :
            
            
            {i_the_length_of_all_the_text_0_i}
            {
                
                ( the_way_to_do_a_small_realistic_hologram_of_a_multer__with_a_very_good_description_of_how_to_do_that_with_even_examples_to_try )
                
                ( give examples_of_how_to_mult_some_real_object )
                
                ( add a section of question answer ) 
                
                
            }
            
            
            {i_the_length_of_all_the_text_1_i}
            {
                
                
                ( the_way_to_do_a_small_realistic_hologram_of_a_multer__with_a_very_good_description_of_how_to_do_that_with_even_examples_to_try )
                
                ( give examples_of_how_to_mult_some_real_object )
                
                ( with_even_more_explication_and_deeper_definition__you_can_even_impliment_videos_rigth_here_with_some_format )
                
                ( add a section of question answer ) 
                
            }
            
            
        and let the function five you more explication then that . and then go back and do the same with the second point :
            
            
            
            {i_the_length_of_all_the_text_1_i}
            {
                
                ( the_way_to_do_a_good_and_powerful_realistic_hologram_of_a_multer__with_a_very_good_description_of_how_to_do_that_with_even_examples_to_try )
                
                
                ( give examples_of_how_to_mult_some_real_object )
                
                
                ( add a section of question answer ) 
                
            }
            
        
        and put the most explicative and good one for you in the function like first time . and you will get more explication of things .
        
        it is called going deeper into one point using a function .
        
        
        
    
    
    . make a good powerful way to scan real thing even in 3 Dimenssion . and define each atome in it if it is possible and in the i_safe_memory_ioi_i . 
    
    
    
    
    . now we should have :
        
        
        i_secret_ioi_i
        
        i_hypnotic_ioi_i
        
        
    
    . do a good powerful interface of explaning something using the discution official .
    
    
    . solve problems in math . do even functions that solve the problem of math nicely .
    
    
    . do a good powerful interface to mange and to do the updates ( i_update_ioi_i )  .
    
    . do a good powerful interface to do your work in liberary to use later in the programming languages . like python ( we should unify to ( python ) in programming and then to c and then to assembly  )  ( i_unify_ioi_i ) .
    
    
    . make a good powerful interface to do models ( i_modele_ioi_i ) .

    
    . now make a good powerful interface of manufacutring the air into other object . like : water , iron .
    
    
    . now make a good powerful interface to unmanufacutring the object back to air .
    
    
    . do a good powerful interface to use my_artificial_intlligance_of_bot_of_chat .
    
    
    . now make ( i_youtube_functional_ioi_i ) .
    
    
    . do a good powerful interface to see the length of mix of my_artificial_intelligance_of_bot_of_chat after use . and define the minimum mix to get the_first_succesful_number .
    
    
    
    . make a good regime of doing the discution official . for example : 1 time per second with maximum power of my_artificial_intelligance_of_bot_of_chat ( you can do the acceleration to get the maximum mix and do the number of cycles : the_length_of_the_maximum_mix * min(max(( ( the minimum mix to get the_first_succesful_number ) + the_value_of_last_( word or phrase )_provided_by_my_artificial_intelligance_of_bot_of_chat  ( you can know that by trying from before . 1 cycle . and then try again with that value that you have ( in integer )  )), 1), the_safe_size_of_file) . and use the 4 mixers one after another in the discution . it means speech 1 mixer 1 . speech 2 mixers 2 . speech 3 mixers 3 . speech 4 mixers 4 . and then get back to mixer 1 . all of that with ( generater_of_word == True , generater_of_phrase == True , not_counted_characteres_1 = [""] ) ) . you can use this discution even more then 1 time per second . if you have a task to do .
    
    
    . make a good powerful interface to go deeper into my life ( the life of principal_central i_0 Billale Debouci ) even in the past . 
    
    
    . try your best to do another "the artificial intelligance functional"_4 with a modification now . each word in there use my mixer to get all words that have the same meaning . it mean use the function to discus the meaning of each word provided by the mixer ( who mix between all caracters ) . put all of those same words near by the word source itself . and use allways the latest generation of "the artificial intelligance functional" . 
    
    
    . use my_artificial_intelligance_of_bot_of_chat in i_youtube_functional_ioi_i officialy .
    
    
    . make a good powerful interface to do to you something . if you have a function of i_function_0_i . use it in the first point with the guy that are applied to him and then do your name and your specific information right after . for example :
        
        
    
        {i_the_length_of_all_the_text_0_i}
        {
            
            ( the_specific_information_of_the_guy_that_function_is_for )
            
            ( a_great_description_suitable_for_you )
            
            ( add a section of question answer ) 
            
            
        }
        
        
        {i_the_length_of_all_the_text_1_i}
        {
            
            
            
            ( the_specific_information_of_you )
            
    
    
    and then you let the function keep go . to see how to do that on you .
    
    
    . make a good powerful interface of trading . and use my work for that .
    
    
    . make a good powerful interface of making food ( from reproduction of food to cooking and so on ) .
    
    
    . make a good powerful motor .
    
    . make a good powerful cooler down of temperature .
    
    
    . make a good powerful warmer up of temperature .
    
    . make a good powerful layer that contain 2 layers smoller then him . layer 1 for cooling down the temperature and layer 2 to warm up the temperature .
    
    . make a good powerful box multiplyer of power . for example :
        
        
        when you make a baccarat . from a side 100 teeth and from the other side 10 teeth . and you attache them such as the attachement look like that :
            
            i_relation_0_i = [[10, 100] , [10, 100], [100, 10], [100, 10]]
            
        you will have more power at the end . like 2 times approximatly .
        
        make more then 150 of that i_relation_0_i .
        
        remember to cool him down so he can work .
        
            
    . make a good powerful box maker of hologram ( reader ( it means he can see ) and writer ( it means he can create light hologram . even lizer ) ) .
            
            
        
    
    . make a hologram . you can think of the hologram as an image in 3 Dimenssion from light . you can pass your hand into it . 
    
    . make testers of hologram .
    
        
    
    
    . make a good powerful interface for the discution official for "the artificial intelligance functional" to request a discution official with the memebers that it commands .
    
    
    
    
    . make a good powerful interface to handle the health . by remanufacutring the living body . you can for example :
        
        
        
        . ask for regeneration of body to be healthy and youngy . 
        
        
    
    
    . make a good powerful interface of how to make a height quality of hotel . even around simulations .  
    
    
    
    
    
    . make a good powerful interface to manufacture the air to food ( it is a great tool in the hotel ) . and to manufacture the shit to air .
    
    
    
    . make a good powerful interface of how to read the mind . for example :
        
        
        
        . understanding the activity of brain  .
        
        
        
    
    
    
    . make a good powerful interface of how to diffrentiate between :
        
        
        . landers that are respecting principal_central . and respecting me .
        
        
        . landers that are ( not respecting principal_central ) and  ( not respecting me ) .
        
        
        . landing that are alive .
        
        
        . landing that are not alife .
        
        
        
        
        
        
    
    
    . make a good powerful interface of bank .
    
    
    
    
    
    . make a good powerful interface of how to make a height quality of rountes to drive to the hotel . even around simulations .  
    
    
    . make a good powerful interface of recognition . and use the help of my way of functions .



    
    






#-----------------------------------------------------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------------------------------------------------






i have an idea .

lets make a "artificial intelligance functional" . type 2


you should impliment this file :
    
    "i_unicode_characters_1_i.csv"
    
    


put this file of all char with there description in the beginning .

and then put another word . so the input is like that :
    
    
    {i_length_0_i}
    {
        
        i_content_of_i("i_unicode_characters_1_i.csv")
        
        {i_length_1_i}
        {
            
            
            i_the_word_1_with_it_definition_and_with_some_extra_information__even_code___i
            
            i_put_even_a_section_of_question_and_answer__put_some_example__0_i
            
            
            
        }
        
    
    

and then we train the function to find the next word ( we should have 3 word from before ) . 


and then the output is like that :
    
    
    
    {i_length_2_i}
    {
        
        
        i_the_word_2_with_it_definition_and_with_some_extra_information__even_code___i
        
        
        i_put_even_a_section_of_question_and_answer__put_some_example__1_i
        
        
        
    }
    
    
    


and we train the function a    gain but this time the input is like that :
    
    
    
    {i_length_0_i}
    {
        
        i_content_of_i("i_unicode_characters_1_i.csv")
        
        {i_length_1_i}
        {
            
            
            i_the_word_1_with_it_definition_and_with_some_extra_information__even_code___i
            
            
            i_put_even_a_section_of_question_and_answer__put_some_example__0_i
            
            
        }
        
        
        
        {i_length_2_i}
        {
            
            
            i_the_word_2_with_it_definition_and_with_some_extra_information__even_code___i
            
            
            i_put_even_a_section_of_question_and_answer__put_some_example__1_i
            
            
        }
        
        
    
    
and the output should be like that :
    
    
    
    
    
    {i_length_3_i}
    {
        
        
        i_the_word_3_with_it_definition_and_with_some_extra_information__even_code___i
        
        
        i_put_even_a_section_of_question_and_answer__put_some_example__2_i
        
        
        
    }
    
    


and then we have it . the function that are so powerful .

we let the function bring more words .

we can even talk to it and speak to it ( by changing the input ) . 


and put this condition :
    
    i_var_of_minimum_words_0_i = "length_of_mix"
    
    

you can even impliment other languages .


and put this condition :
    
    i_var_of_minimum_languages_0_i = "length_of_mix"






and you should accelerate the mix to find the lowest function in cosumation of memory .






#-----------------------------------------------------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------------------------------------------------








i have an idea .


you can use this :
    
    
    i_get_expretion_1_i()
    
    


to use it as function type 2 . like what we talked recently ,



so . you tokenize all your char with "ord()" in python .


and you got 3 items :
    
    
    item_1 : 
        
        
        who have this :
            
            
            {i_length_0_i}
            {
                
                i_content_of_i("i_unicode_characters_1_i.csv") # or the equivalant of each char and his definition 
                
                {i_length_1_i}
                {
                    
                    
                    i_the_item_1_with_it_definition_and_with_some_extra_information__even_code___i
                    
                    i_put_even_a_section_of_question_and_answer__put_some_example__0_i
                    
                    
                    
                }
                
            
            
        
        
    
    
    item_2 : 
        
        
        who have this :
            
            
            
            {i_length_2_i}
            {
                
                
                i_the_item_2_with_it_definition_and_with_some_extra_information__even_code___i
                
                
                i_put_even_a_section_of_question_and_answer__put_some_example__1_i
                
                
                
            }
            
            
            
        
        
    
    
    
    item_3 : 
        
        
        
        who have this :
            
            
            
            {i_length_3_i}
            {
                
                
                i_the_item_3_with_it_definition_and_with_some_extra_information__even_code___i
                
                
                i_put_even_a_section_of_question_and_answer__put_some_example__2_i
                
                
                
            }
            
            
            
            
        
        
    




you should do like this :
    
    
    i_tokenized_item_1_i === list of all char in numbers .
    
    
    i_tokenized_item_2_i === list of all char in numbers .
    
    
    i_tokenized_item_3_i === list of all char in numbers .
    
    
    
    



and we work jsut with numbers .
    
    
    
    
    
    i_list_0_i = [i_tokenized_item_1_i, i_tokenized_item_2_i, i_tokenized_item_3_i]
    
    
    
    i_v_0_i = i_get_list_of_equal_0_i(i_list_of_item_0_i=i_list_0_i)
    
    
    i_list_of_equal_0_i = i_v_0_i[0]
    
    
    # you can put right here the maximum length of the mix 
    
    i_limit_length_of_mix_0_i = 2
    
    
    
    
    # i_list_of_input_0_i should aqual to : [ [ numbers "the content of input" ] , ]
    
    
    
    i_list_of_input_0_i = i_v_0_i[1]
    
    
    
    
    





and then you use the function :
    
    
    i_get_expretion_1_i()
    
    



to extract some expretions :
    
    
    "function_1"
    
    "function_2"
    
    ...
    
    and so on 




and then you should chose the one of them that use the lowest memory .

lets call it : "the function 1" .


you should do like this :
    
    
    
    def i_function_0_i(i_list_of_index_of_dimenssions_0_i, i_list_of_input_0_i):
        
        
        # it should be the same as : i_content_of_import_0_i 
        
        _____the_section_of_import_____
        
        
        i_list_of_v_counters_0_i = [0]
        
        
        i_v_0_i =  _____the_function_that_you_have_____
        
        
        return [i_v_0_i, i_list_of_index_of_dimenssions_0_i, i_list_of_input_0_i, i_list_of_v_counters_0_i]
        
        
        
        
    
    
    


and then you use it .




to use the function you should :
    
    
    in the input you put :
        
        i_list_0_i = i_tokenized_item_1_i + i_tokenized_item_2_i
        
        
    
    and expect to see : i_tokenized_item_3_i
    
    
    
    and then you do :
        
        
        i_list_0_i = i_tokenized_item_1_i + i_tokenized_item_2_i + i_tokenized_item_3_i
        
        
    
    and you expect to have a new item . wich is : i_tokenized_item_4_i
    
    
    and then you do :
        
        
        i_list_0_i = i_tokenized_item_1_i + i_tokenized_item_2_i + i_tokenized_item_3_i + i_tokenized_item_4_i
        
        
    
    
    and you expect : i_tokenized_item_5_i
    
    
    and so on step by step :
        
        
        
        i_list_0_i = i_tokenized_item_1_i + i_tokenized_item_2_i + i_tokenized_item_3_i + ... + i_tokenized_item_n_i
        
        
    
    
    
    


of course you untokenize each item . to see his content . and to read the new information .





#-----------------------------------------------------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------------------------------------------------



i have an idea .


lets_make a model capable of talking .


we should start by the language .

so make :
    
    
    
    
    i_content_of_i("i_unicode_characters_1_i.csv") # or the equivalant of each char and his definition 
    
    
    {i_length_of_the_language_0_i}
    {
        
        
        
        # lets start with "english" .
        
        i_objective__defintion_and_description__of_the_language_0_i
        
        
        
        
        
        
        
    


as initialization ( it means before item_1 ) .


and then we do item_1 :
    
    

    {i_length_1_i}
    {
        
        
        i_the_item_1_with_it_definition_and_with_some_extra_information__even_code___i
        
        i_put_even_a_section_of_question_and_answer__put_some_example__0_i
        
        
        
    }
    



in item_1 we do the words now .

lets start with those words : "not" , "and" , "or"

so :
    
    
    item_1 : the word "not" with always an objective ( defintion and description ) . and with a section of question and answer .
    
    
    item_2 : the word "and" with always an objective ( defintion and description ) . and with a section of question and answer .
    
    
    item_3 : the word "or" with always an objective ( defintion and description ) . and with a section of question and answer .
    
    


and keep the words in between those : ""



and then . if you have compute 

you can do the number of words in 1 language is equal to : the_maximum_length_of_mix .

you can do that by :
    
    
    the_length_of_language = the_maximum_length_of_mix * the_maximum_length_of_definition_of_word__it_means_the_item__
    
    



now . after that . you should train the function with just those 3 items . 

and here we have the function .

and you can bring text using the function .


you should make the maximum length of the mix also as the number of language .


it means you keep waiting for new text to apeare . until there many languages .

exactly : the_number_of_the_maximum_length_of_mix


so after that we have many languages .




and now to talk to the the model ( the function ) . 

you should do this in the input of the function :
    
    
    all_the_text_that_we_have_from_the_function
    
    # here you add a language called "english" again 
    
    
    
    {i_length_of_the_language_0_i}
    {
        
        
        
        # lets start with "english" .
        
        i_same_objective__defintion_and_description__of_the_language_0_i
        
        
        
        # here you add the word "not"
        
        
        {i_length_1_i}
        {
            
            
            i_the_item_1_with_it_definition_and_with_some_extra_information__even_code___i
            
            i_put_even_a_section_of_question_and_answer__put_some_example__0_i
            
        
        
    
    
    


but right here you add an uncomplete section of question and answer .

as if you are trying to say to the function : "finish by adding the answer to the question"



if you got to the limit of the length in a discution 

you can simply multiply the langth of the section of question_and_answer by 2 .

and give it as an input again . and see if it work .

you can keep doing that until you are satisfyed by the answer .

is like you are trying to say to the function : "try to finish the answer but with a longer text this time"


you should play this game : "game of the langth of the text" 

with the function .

also it work with : "the length of the item completly" and "the length of the language completely"


remark :
    
    you should give ( the documentation of the programming language and the function of the compiler if it is possible ) as an input 
    
    before you ask questions about that programming language . 
    
    
    





#-----------------------------------------------------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------------------------------------------------








    










    
    










'''




















import ast


import sys


import os


from pathlib import Path


import i_my_mixer_1_i


import importlib


import traceback





cwd = os.path.dirname(os.path.abspath(__file__))










# start section of parameter 

# ------------------------------------------------------------------------------

# start_section_of_parameter 












i_list_of_variables_0_i = [" i_v_0_i ", " i_v_1_i ", " i_v_2_i "]






i_operation_0_i = " i_v_0_i  +  i_v_0_i "




i_content_of_import_0_i = r"""


import math





"""




i_init_of_variables_0_i = r"""



i_v_0_i = 1



"""





# i am will use this commad to test and produce an answer .

# i will replace _____sys_executable_____ by sys.executable . and i will replace _____i_file_0_i_____ by the path of the file .

#i_command_to_run_a_file_in_python_0_i = "_____sys_executable_____ _____i_file_0_i_____"








# end_section_of_parameter 

# -----------------------------------------------------------------------------

# end section of parameter 














i_file_0_i = os.path.join(cwd, "i_main_of_test_2_i.py")


i_file_1_i = os.path.join(cwd, "i_main_of_test_2_0_i.py")


i_file_4_i = os.path.join(cwd, "i_file_of_semaphore_of_error_compilation_0_i.txt")



# this file should contain the mix . like : [0, 0, 0] 

i_file_5_i = os.path.join(cwd, "i_mix_of_arithmetic_expretion_0_i.txt")


# this file should contain the result of mix useing the tokenized items 

i_file_6_i = os.path.join(cwd, "i_expretion_of_arithmetic_expretion_0_i.txt")





i_file_arithmetic_expretion_0_i = os.path.join(cwd, "i_file_of_result_of_arithmetic_expretion_0_i.txt")







i_content_of_testing_0_i = r"""













_____i_section_of_import_0_i_____






import os



cwd = os.path.dirname(os.path.abspath(__file__))







i_var_of_result_0_i = False






_____i_variables_0_i_____




_____i_init_of_variables_1_i_____





if ( ( ( _____i_expretion_0_i_____ ) + 1 ) >= 10 ):
    
    
    
    i_var_of_result_0_i = True
    
    
else:
    
    
    
    
    i_var_of_result_0_i = True
    
    
    



i_file_4_i = os.path.join(cwd, "i_file_of_semaphore_of_error_compilation_0_i.txt")





with open(i_file_4_i, "w") as f_:
    
    
    f_.write("False")
    









"""






i_content_of_testing_1_i = r"""













from pathlib import Path


import os



cwd = os.path.dirname(os.path.abspath(__file__))





_____i_section_of_import_0_i_____







_____i_variables_0_i_____




_____i_init_of_variables_1_i_____








def i_main_0_i():
    
    
    
    i_var_of_result_0_i = False
    
    
    
    
    if ( ( ( _____i_expretion_0_i_____ ) + 1 ) >= 10 ):
        
        
        
        i_var_of_result_0_i = True
        
        
    else:
        
        
        
        
        i_var_of_result_0_i = True
        
        
        
    
    
    
    i_file_4_i = os.path.join(cwd, "i_file_of_semaphore_of_error_compilation_0_i.txt")
    
    
    
    
    
    with open(i_file_4_i, "w") as f_:
        
        
        f_.write("False")
        
    
    
    
    
    i_file_arithmetic_expretion_0_i = os.path.join(cwd, "i_file_of_result_of_arithmetic_expretion_0_i.txt")
    
    
    i_d_0_i = Path(i_file_arithmetic_expretion_0_i)
    
    
    i_d_0_i.write_text(f"{_____i_expretion_0_i_____}")
    
    
    
    
    
    
    


i_main_0_i()








"""







def i_get_semaphore_of_error_compilation_0_i(
                                            
                                            i_list_of_variables_0_i, 
                                            
                                            i_operation_0_i, 
                                            
                                            i_content_of_import_0_i, 
                                            
                                            i_init_of_variables_0_i,
                                            
                                            i_command_to_run_a_file_in_python_0_i
                                            
                                            
                                            ):
    
    
    
    
    i_content_0_i = i_content_of_testing_0_i
    
    
        
        
        
    
    
    
    
    
    
    
    i_content_of_variables_0_i = "\n\n"
    
    
    i_counter_0_i = 0
    
    
    while (i_counter_0_i < len(i_list_of_variables_0_i)):
        
        
        
        
        i_var_0_i = i_list_of_variables_0_i[i_counter_0_i]
        
        
        i_counter_1_i = 0
        
        
        while ((i_counter_1_i < len(i_var_0_i)) and (i_var_0_i[i_counter_1_i] == " ")):
            
            
            i_counter_1_i += 1
            
            
            
        
        i_var_0_i = i_var_0_i[i_counter_1_i:]
        
        
        i_content_of_variables_0_i += i_var_0_i + " = 1\n\n"
        
        
        
        i_counter_0_i += 1
        
        
        
    
    
    
    
    
    
    
    
    
    i_content_0_i = i_content_0_i.replace("_____i_section_of_import_0_i_____", i_content_of_import_0_i)
    
    
    
    
    i_content_0_i = i_content_0_i.replace("_____i_variables_0_i_____", i_content_of_variables_0_i)
    
    
    
    
    i_content_0_i = i_content_0_i.replace("_____i_expretion_0_i_____", i_operation_0_i)
    
    
    
    
    
    i_content_0_i = i_content_0_i.replace("_____i_init_of_variables_1_i_____", i_init_of_variables_0_i)
    
    
    
    
    
    
    
    
    with open(i_file_1_i, "w") as f_:
        
        
        f_.write(i_content_0_i)
        
        
        
        
        
    
    
    
    
    
    
    with open(i_file_4_i, "w") as f_:
        
        
        f_.write("True")
        
        
    
    
    
    
    i_comman_0_i = i_command_to_run_a_file_in_python_0_i
    
    
    i_comman_0_i = i_comman_0_i.replace("_____sys_executable_____", f"{sys.executable}")
    
    
    i_comman_0_i = i_comman_0_i.replace("_____i_file_0_i_____", f"{i_file_1_i}")
    
    
    
    
    os.system(i_comman_0_i)
    
    
    
    
    
    
    
    
    i_content_1_i = ""
    
    
    with open(i_file_4_i, "r") as f_:
        
        
        i_content_1_i = f_.read(os.path.getsize(i_file_4_i))
        
        
    
    
    
    
    
    #print(f"i_content_1_i = {i_content_1_i} .") 
    
    
    if (i_content_1_i == "True"):
        
        
        i_var_of_error_compilation_0_i = True
        
        
    elif (i_content_1_i == "False"):
        
        
        i_var_of_error_compilation_0_i = False
        
        
        
    
    
    
    
    return i_var_of_error_compilation_0_i

























def i_get_semaphore_of_error_compilation_1_i(
                                        
                                        i_list_of_variables_0_i, 
                                        
                                        i_operation_0_i, 
                                        
                                        i_content_of_import_0_i, 
                                        
                                        i_init_of_variables_0_i,
                                        
                                        i_command_to_run_a_file_in_python_0_i
                                        
                                        
                                        ):
    
    
    
    
    i_content_0_i = i_content_of_testing_1_i
    
    
        
        
        
    
    
    
    i_file_0_0_i = os.path.join(cwd, "i_file_lib_0_i.py")
    
    
    
    
    i_content_of_variables_0_i = "\n\n"
    
    
    i_counter_0_i = 0
    
    
    while (i_counter_0_i < len(i_list_of_variables_0_i)):
        
        
        
        
        i_var_0_i = i_list_of_variables_0_i[i_counter_0_i]
        
        
        i_counter_1_i = 0
        
        
        while ((i_counter_1_i < len(i_var_0_i)) and (i_var_0_i[i_counter_1_i] == " ")):
            
            
            i_counter_1_i += 1
            
            
            
        
        i_var_0_i = i_var_0_i[i_counter_1_i:]
        
        
        i_content_of_variables_0_i += i_var_0_i + " = 1\n\n"
        
        
        
        i_counter_0_i += 1
        
        
        
    
    
    
    
    
    
    
    
    
    i_content_0_i = i_content_0_i.replace("_____i_section_of_import_0_i_____", i_content_of_import_0_i)
    
    
    
    
    i_content_0_i = i_content_0_i.replace("_____i_variables_0_i_____", i_content_of_variables_0_i)
    
    
    
    
    i_content_0_i = i_content_0_i.replace("_____i_expretion_0_i_____", i_operation_0_i)
    
    
    
    
    
    i_content_0_i = i_content_0_i.replace("_____i_init_of_variables_1_i_____", i_init_of_variables_0_i)
    
    
    
    
    
    
    
        
    
    
    i_d_0_i = Path(i_file_0_0_i)
    
    
    i_d_0_i.write_text(i_content_0_i)
    
    
    
    
    
    with open(i_file_4_i, "w") as f_:
        
        
        f_.write("True")
        
        
    
    
    
    i_d_0_i = Path(i_file_arithmetic_expretion_0_i)
    
    
    i_d_0_i.write_text("")
    
    
    
    
    i_comman_0_i = i_command_to_run_a_file_in_python_0_i
    
    
    i_comman_0_i = i_comman_0_i.replace("_____sys_executable_____", f"{sys.executable}")
    
    
    i_comman_0_i = i_comman_0_i.replace("_____i_file_0_i_____", f"{i_file_0_0_i}")
    
    
    
    
    os.system(i_comman_0_i)
    
    
    
    
    
    
    
    
    i_d_0_i = Path(i_file_arithmetic_expretion_0_i)
    
    
    i_v_0_i = i_d_0_i.read_text()
    
    
    
    
    
    return i_v_0_i
    
    
    


def i_extract_list_from_file_0_i(i_file_of_extraction_0_i):
    
    
    i_file_0_0_i = os.path.join(cwd, "i_file_lib_0_i.py")
    
    i_d_0_i = Path(i_file_of_extraction_0_i)
    
    i_content_0_i = i_d_0_i.read_text()
    
        
    
    
    i_d_1_i = Path(i_file_0_0_i)
    
    i_d_1_i.write_text("")
    
    
    i_d_1_i = Path(i_file_0_0_i).open("a")
    
    
    i_d_1_i.write("def i_main_0_i():\n")
    
    
    
    i_d_1_i.write(f"    i_v_0_i = {i_content_0_i}\n")
    
    
    
    i_d_1_i.write(f"    return i_v_0_i\n")
    
    
    i_d_1_i.close()
    
    
    i_e_0_i = ""
    
    try:
        
        import i_file_lib_0_i
        
        importlib.reload(i_file_lib_0_i)
        
        return i_file_lib_0_i.i_main_0_i()
    
    except Exception as i_e_1_i:
        
            
        traceback.print_exc()
        
        i_error_1_i = traceback.format_exc()
        
        
        i_e_0_i = str(i_e_1_i)
        
        i_semaphore_of_error_0_i = True
        
        
        
    
    
    return []
    




def i_get_equivalant_in_token_0_i(i_list_of_mix_0_i, i_list_of_token_of_mix_0_i):
    
    
    i_resulted_content_0_i = ""
    
    i_counter_0_i = 0
    
    while (i_counter_0_i < len(i_list_of_mix_0_i)):
        
        
        i_resulted_content_0_i += i_list_of_token_of_mix_0_i[i_list_of_mix_0_i[i_counter_0_i]]
        
        
        
        i_counter_0_i += 1
        
        
        
    
    
    
    return i_resulted_content_0_i
    
    
    
    



def i_main_of_find_the_expretion_1_i(i_command_to_run_a_file_in_python_0_i):
    
    
    
    '''
    
    
    [" + ", " - ", " * ", " / ", " // ", " ** ", " % " , " if ", " else ", " == ", " >= ", " <= ", " > ", " < ", " != ", " := ", " ( ", " ) ", " [ ", " ] ", " , ", " for ", " in "]
    
    
    ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "."]
    
    
    add your operators and put it between 2 spaces
    
    
    add the functions if you have ( do not put them in between 2 spaces ) . ( remember to declare your function in i_init_of_variables_0_i if they are not declared ) . Example :
        
        
        ["cos", "sin", "tan", "range", "len", ...]
        
        
    
    
    
    
    add ( your variables separatly . Ex : [" x1 ", " x2 ", ...] ) or ( as list . Ex : i_list_of_input_0_i . that contain all the values of your variables . 
    
        and remember to declare the list like : i_list_of_input_0_i = ["value_of_variable_1", "value_of_variable_2", ...] ) .
    
    
    
    
    
    '''
    
    
    
    
    i_list_of_token_of_mix_0_i = [
                                
                                
                                
                                " + ", " - ", " * ", " / ", " // ", " ** ", " % " , " if ", " else ", " == ", 
                                
                                " >= ", " <= ", " > ", " < ", " != ", " := ", " ( ", " ) ", " [ ", " ] ", " , ", 
                                
                                " for ", " in ", " : ", 
                                
                                
                                "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", ".", 
                                
                                
                                " True ", " False ", 
                                
                                
                                " range ", " len ", " type ", " list ", " int ", " float ", " lambda ", " iter ", " while ", 
                                
                                
                                " i_list_of_v_counters_0_i ", " i_list_of_index_of_dimenssions_0_i ", " i_list_of_input_0_i ", 
                                
                                
                                
                                
                                
                                ]
                                
                                
    
    
    
    
    
    
    
    
    
    
    
    i_list_of_variables_0_i = [" i_list_of_v_counters_0_i ", " i_list_of_index_of_dimenssions_0_i ", " i_list_of_input_0_i "]
    
    
    
    
    
    
    i_operation_0_i = ""
    
    
    
    
    i_content_of_import_0_i = r"""
    
    
    
    
    
    """
    
    
    
    
    i_init_of_variables_0_i = r"""
    


i_list_of_v_counters_0_i = [0]


i_list_of_index_of_dimenssions_0_i = [0]


i_list_of_input_0_i = [0]

    
    
    """
    
    
    
    
    
    
    
    i_list_of_mix_0_i = i_extract_list_from_file_0_i(i_file_of_extraction_0_i=i_file_5_i)
    
    
    
    i_list_of_mix_0_i = i_my_mixer_1_i.i_next_step_0_i(i_list_0_i=i_list_of_mix_0_i, i_number_of_element__minus_1__0_i=( len(i_list_of_token_of_mix_0_i) - 1 ))
    
    
    
    
    
    i_operation_0_i = i_get_equivalant_in_token_0_i(i_list_of_mix_0_i=i_list_of_mix_0_i, i_list_of_token_of_mix_0_i=i_list_of_token_of_mix_0_i)
    
    
    
    
    
    
    
    
    i_sempahore_of_error_compilation_0_i = i_get_semaphore_of_error_compilation_0_i(
                                            
                                            i_list_of_variables_0_i, 
                                            
                                            i_operation_0_i, 
                                            
                                            i_content_of_import_0_i, 
                                            
                                            i_init_of_variables_0_i,
                                            
                                            i_command_to_run_a_file_in_python_0_i
                                            
                                            )
                                            
    
    
    
    
    i_d_0_i = Path(i_file_5_i)
    
    i_d_0_i.write_text(f"{i_list_of_mix_0_i}")
    
    
    
    
    i_d_1_i = Path(i_file_6_i)
    
    i_d_1_i.write_text(f"{i_operation_0_i}")
    
    
    
    
    
    return [i_sempahore_of_error_compilation_0_i]
    
    
    
    
    
    
    
    
    







def i_finder_of_the_expretion_1_i(
                                
                                
                                i_init_of_variables_0_i, 
                                
                                i_list_of_mix_0_i, 
                                
                                i_content_of_import_0_i,
                                
                                i_command_to_run_a_file_in_python_0_i,
                                
                                i_number_of_mixer_0_i
                                
                                
                                ):
    
    
    
    '''
    
    
    [" + ", " - ", " * ", " / ", " // ", " ** ", " % " , " if ", " else ", " == ", " >= ", " <= ", " > ", " < ", " != ", " := ", " ( ", " ) ", " [ ", " ] ", " , ", " for ", " in "]
    
    
    ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "."]
    
    
    add your operators and put it between 2 spaces
    
    
    add the functions if you have ( do not put them in between 2 spaces ) . ( remember to declare your function in i_init_of_variables_0_i if they are not declared ) . Example :
        
        
        ["cos", "sin", "tan", "range", "len", ...]
        
        
    
    
    
    
    add ( your variables separatly . Ex : [" x1 ", " x2 ", ...] ) or ( as list . Ex : i_list_of_input_0_i . that contain all the values of your variables . 
    
        and remember to declare the list like : i_list_of_input_0_i = ["value_of_variable_1", "value_of_variable_2", ...] ) .
    
    
    
    
    
    '''
    
    
    
    
    i_list_of_token_of_mix_0_i = [
                                
                                
                                " + ", " - ", " * ", " / ", " // ", " ** ", " % " , " if ", " else ", " == ", 
                                
                                " >= ", " <= ", " > ", " < ", " != ", " := ", " ( ", " ) ", " [ ", " ] ", " , ", 
                                
                                " for ", " in ", " : ", 
                                
                                
                                "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", ".", 
                                
                                
                                " True ", " False ", 
                                
                                
                                " range ", " len ", " type ", " list ", " int ", " float ", " lambda ", " iter ", " while ", 
                                
                                
                                " i_list_of_v_counters_0_i ", " i_list_of_index_of_dimenssions_0_i ", " i_list_of_input_0_i ", 
                                
                                
                                
                                
                                ]
                                
                                
    
    
    
    
    
    
    
    
    
    
    
    i_list_of_variables_0_i = [" i_list_of_v_counters_0_i ", " i_list_of_index_of_dimenssions_0_i ", " i_list_of_input_0_i "]
    
    
    
    
    
    
    i_operation_0_i = ""
    
    
    
    
    
    if (i_number_of_mixer_0_i == 0):
        
        
        
        i_list_of_mix_0_i = i_my_mixer_1_i.i_next_step_0_i(i_list_0_i=i_list_of_mix_0_i, i_number_of_element__minus_1__0_i=( len(i_list_of_token_of_mix_0_i) - 1 ))
        
        
        
    elif (i_number_of_mixer_0_i == 1):
        
        
        
        i_list_of_mix_0_i = i_my_mixer_1_i.i_next_step_1_i(i_list_0_i=i_list_of_mix_0_i, i_number_of_element__minus_1__0_i=( len(i_list_of_token_of_mix_0_i) - 1 ))
        
        
        
    elif (i_number_of_mixer_0_i == 2):
        
        
        
        i_list_of_mix_0_i = i_my_mixer_1_i.i_next_step_2_i(i_list_0_i=i_list_of_mix_0_i, i_number_of_element__minus_1__0_i=( len(i_list_of_token_of_mix_0_i) - 1 ))
        
        
        
    elif (i_number_of_mixer_0_i == 3):
        
        
        
        i_list_of_mix_0_i = i_my_mixer_1_i.i_next_step_3_i(i_list_0_i=i_list_of_mix_0_i, i_number_of_element__minus_1__0_i=( len(i_list_of_token_of_mix_0_i) - 1 ))
        
        
    
    
    i_operation_0_i = i_get_equivalant_in_token_0_i(i_list_of_mix_0_i=i_list_of_mix_0_i, i_list_of_token_of_mix_0_i=i_list_of_token_of_mix_0_i)
    
    
    
    
    
    
    
    
    i_sempahore_of_error_compilation_0_i = i_get_semaphore_of_error_compilation_0_i(
                                            
                                            i_list_of_variables_0_i, 
                                            
                                            i_operation_0_i, 
                                            
                                            i_content_of_import_0_i, 
                                            
                                            i_init_of_variables_0_i,
                                            
                                            i_command_to_run_a_file_in_python_0_i
                                            
                                            )
                                            
    
    
    i_var_0_i = "i_error_compilation_0_i"
    
    
    if (i_sempahore_of_error_compilation_0_i == False):
        
        
        
        i_var_0_i = i_get_semaphore_of_error_compilation_1_i(
                                                
                                                i_list_of_variables_0_i, 
                                                
                                                i_operation_0_i, 
                                                
                                                i_content_of_import_0_i, 
                                                
                                                i_init_of_variables_0_i,
                                                
                                                i_command_to_run_a_file_in_python_0_i
                                                
                                                )
                                                
        
        
        
        
    
    
    
    
    i_d_0_i = Path(i_file_5_i)
    
    i_d_0_i.write_text(f"{i_list_of_mix_0_i}")
    
    
    
    
    i_d_1_i = Path(i_file_6_i)
    
    i_d_1_i.write_text(f"{i_operation_0_i}")
    
    
    
    return [i_sempahore_of_error_compilation_0_i, i_list_of_mix_0_i, i_var_0_i, i_operation_0_i]
    
    
    
    
    
    







def i_main_0_i(i_list_of_variables_0_i, i_operation_0_i, i_content_of_import_0_i, i_init_of_variables_0_i):
    
    
    
    
    i_content_0_i = i_content_of_testing_0_i
    
    
        
        
        
    
    
    
    
    
    
    
    i_content_of_variables_0_i = "\n\n"
    
    
    i_counter_0_i = 0
    
    
    while (i_counter_0_i < len(i_list_of_variables_0_i)):
        
        
        
        
        i_var_0_i = i_list_of_variables_0_i[i_counter_0_i]
        
        
        i_counter_1_i = 0
        
        
        while ((i_counter_1_i < len(i_var_0_i)) and (i_var_0_i[i_counter_1_i] == " ")):
            
            
            i_counter_1_i += 1
            
            
            
        
        i_var_0_i = i_var_0_i[i_counter_1_i:]
        
        
        i_content_of_variables_0_i += i_var_0_i + " = 1\n\n"
        
        
        
        i_counter_0_i += 1
        
        
        
    
    
    
    
    
    
    
    
    
    i_content_0_i = i_content_0_i.replace("_____i_section_of_import_0_i_____", i_content_of_import_0_i)
    
    
    
    
    i_content_0_i = i_content_0_i.replace("_____i_variables_0_i_____", i_content_of_variables_0_i)
    
    
    
    
    i_content_0_i = i_content_0_i.replace("_____i_expretion_0_i_____", i_operation_0_i)
    
    
    
    
    
    i_content_0_i = i_content_0_i.replace("_____i_init_of_variables_1_i_____", i_init_of_variables_0_i)
    
    
    
    
    
    
    
    
    with open(i_file_1_i, "w") as f_:
        
        
        f_.write(i_content_0_i)
        
        
        
        
        
    
    
    
    
    
    
    with open(i_file_4_i, "w") as f_:
        
        
        f_.write("True")
        
        
    
    
    
    
    os.system(f"{sys.executable} {i_file_1_i}")
    
    
    
    
    
    
    
    
    i_content_1_i = ""
    
    
    with open(i_file_4_i, "r") as f_:
        
        
        i_content_1_i = f_.read(os.path.getsize(i_file_4_i))
        
        
    
    
    
    
    
    #print(f"i_content_1_i = {i_content_1_i} .") 
    
    
    if (i_content_1_i == "True"):
        
        
        i_var_of_error_compilation_0_i = True
        
        
    elif (i_content_1_i == "False"):
        
        
        i_var_of_error_compilation_0_i = False
        
        
        
    
    
    
    
    return i_var_of_error_compilation_0_i









def i_main_1_i(i_limit_length_to_recherche_0_i, i_content_of_import_0_i):
    
    

    
    i_init_of_variables_0_i = r"""
    


i_list_of_v_counters_0_i = [0]


i_list_of_index_of_dimenssions_0_i = 0


i_list_of_input_0_i = [0]

    
    
    """
    
    
    
    
    
    
    
    
    i_list_of_result_0_i = []
    
    
    i_length_of_mix_0_i = i_limit_length_to_recherche_0_i
    
    
    i_list_of_mix_0_i = []
    
    
    
    i_counter_0_i = 0
    
    while (len(i_list_of_mix_0_i) < i_length_of_mix_0_i):
        
        
        i_v_0_i = i_finder_of_the_expretion_1_i(
                                                
                                                i_init_of_variables_0_i=i_init_of_variables_0_i, 
                                                
                                                i_list_of_mix_0_i=i_list_of_mix_0_i,
                                                
                                                i_content_of_import_0_i=i_content_of_import_0_i
                                                
                                                
                                                )
        
        
        if (i_v_0_i[2] != "i_error_compilation_0_i"):
            
            
            i_list_of_result_0_i.append([i_v_0_i[2], i_v_0_i[3]])
            
            
                
            
            
        
        
        
        i_list_of_mix_0_i = i_v_0_i[1]
        
        
        print(f"i_v_0_i = {i_v_0_i} .")
        
        
    
    
    
    print(f"i_list_of_result_0_i = {i_list_of_result_0_i} .")
    
    
    
    
    return [i_list_of_result_0_i]
    
    
    
    
    







def i_find_best_of_calcule_0_i(
                                
                                i_limit_length_to_recherche_0_i, 
                                
                                i_init_of_variables_0_i, 
                                
                                i_list_of_mix_0_i, 
                                
                                i_content_of_import_0_i,
                                
                                i_command_to_run_a_file_in_python_0_i,
                                
                                i_number_of_mixer_0_i
                                
                                
                                ):
    
    

    
    
    
    
    
    
    
    i_list_of_result_0_i = []
    
    
    i_length_of_mix_0_i = i_limit_length_to_recherche_0_i
    
    
    
    i_counter_0_i = 0
    
    while (len(i_list_of_mix_0_i) < i_length_of_mix_0_i):
        
        
        i_v_0_i = i_finder_of_the_expretion_1_i(
                                                
                                                i_init_of_variables_0_i=i_init_of_variables_0_i, 
                                                
                                                i_list_of_mix_0_i=i_list_of_mix_0_i,
                                                
                                                i_content_of_import_0_i=i_content_of_import_0_i,
                                                
                                                i_command_to_run_a_file_in_python_0_i=i_command_to_run_a_file_in_python_0_i,
                                                
                                                i_number_of_mixer_0_i=i_number_of_mixer_0_i
                                                
                                                
                                                )
        
        
        if (i_v_0_i[2] != "i_error_compilation_0_i"):
            
            
            i_list_of_result_0_i.append([i_v_0_i[2], i_v_0_i[3]])
            
            
                
            
            
        
        
        
        i_list_of_mix_0_i = i_v_0_i[1]
        
        
        print(f"i_v_0_i = {i_v_0_i} .")
        
        
    
    
    
    
    return [i_list_of_result_0_i]
    
    
    
    
    



def i_get_if_it_equal_0_i(i_var_0_i, i_list_0_i, i_function_to_use_0_i):
    
    
    i_list_of_result_0_i = []
    
    
    i_counter_0_i = 0
    
    while (i_counter_0_i < len(i_list_0_i)):
        
        
        
        try:
            
            
            if (i_function_to_use_0_i(i_list_0_i[i_counter_0_i][0]) == i_function_to_use_0_i(i_var_0_i)):
                
                
                i_list_of_result_0_i.append([i_list_0_i[i_counter_0_i][0], i_list_0_i[i_counter_0_i][1]])
                
                
            
        except:
            
            
            i_semaphore_of_error_0_i = True
            
            
            
        
        
        
        
        i_counter_0_i += 1
        
        
        
    
    
    
    return [i_list_of_result_0_i]
    
    



def i_get_position_in_list_0_i(i_position_0_i, i_list_0_i):
    
    
    
    i_list_of_result_0_i = []
    
    
    
    
    i_counter_0_i = 0
    
    
    while (i_counter_0_i < len(i_list_0_i)):
        
        
        
        i_v_0_i = i_list_0_i[i_counter_0_i]
        
        
        i_list_of_result_0_i.append([])
        
        
        i_counter_1_i = 0
        
        while (i_counter_1_i < len(i_v_0_i)):
            
            
            
            i_v_1_i = i_v_0_i[i_counter_1_i]
            
            
            
            i_list_of_result_0_i[-1].append([])
            
            
            
            i_list_of_result_0_i[-1][-1].append(i_v_1_i[i_position_0_i])
            
            
            
            
            
            
            
            i_counter_1_i += 1
            
            
        
        
        i_counter_0_i += 1
        
        
    
    
    
    return [i_list_of_result_0_i]
    
    








def i_get_commun_in_list_0_i(i_list_0_i):
    
    
    
    i_list_1_i = i_get_position_in_list_0_i(i_position_0_i=1, i_list_0_i=i_list_0_i)[0]
    
    
    
    
    i_list_of_result_0_i = []
    
    i_counter_0_i = 0
    
    
    while (i_counter_0_i < len(i_list_1_i)):
        
        
        
        i_v_0_i = i_list_1_i[i_counter_0_i]
        
        
        
        i_counter_1_i = 0
        
        while (i_counter_1_i < len(i_v_0_i)):
            
            
            i_v_1_i = i_v_0_i[i_counter_1_i]
            
            
            
            
            i_semaphore_of_add_0_i = True
            
            
            i_counter_2_i = 0
            
            while (i_counter_2_i < len(i_list_1_i)):
                
                
                
                if ( not ( i_v_1_i in i_list_1_i[i_counter_2_i] ) ):
                    
                    
                    i_semaphore_of_add_0_i = False
                    
                    
                
                
                i_counter_2_i += 1
                
                
                
            
            
            
            if (i_semaphore_of_add_0_i == True):
                
                
                i_list_of_result_0_i.append(i_v_1_i)
                
                
            
            
            
            
            
            
            i_counter_1_i += 1
            
            
        
        
        
        
        i_counter_0_i += 1
        
        
    
    
    
    
    return [i_list_of_result_0_i]
    
    
    




def i_function_to_unify_0_i(i_str_0_i):
    
    
    
    import i_math_i_am_i_1_i
    
    
    number_of_digit_after_the_floating_point = 2
    
    
    
    
    
    
    i_operation_0_i = f"{i_str_0_i} + 0.0"
    
    
    
    i_m_0_i = i_math_i_am_i_1_i.calculatrice_2(s=i_operation_0_i, l_=[], n=0, number_of_digit_after_the_floating_point_=number_of_digit_after_the_floating_point, e=False)
    
    
    if (i_m_0_i[0] == False):
        
        
        
        
        i_v_0_i = i_m_0_i[1][0]
        
        
        i_v_1_i = i_v_0_i.split(".")
        
        
        if (len(i_v_1_i) == 2):
            
            
            i_v_of_result_0_i = i_v_1_i[0] + "." + i_v_1_i[:min(number_of_digit_after_the_floating_point, len(i_v_1_i[1]))]
            
            
        else:
            
            
            i_v_of_result_0_i = i_v_1_i[0] 
            
            
            
        
        
        
    else:
        
        
        
        i_v_of_result_0_i = False
        
        
    
    
    
    return i_v_of_result_0_i
    
    
    
    







def i_get_expretion_0_i(
                        
                        i_list_of_equal_0_i, 
                        
                        i_list_of_input_0_i, 
                        
                        i_limit_length_of_mix_0_i, 
                        
                        i_list_of_mix_0_i, 
                        
                        i_function_to_use_0_i, 
                        
                        i_content_of_import_0_i,
                        
                        i_command_to_run_a_file_in_python_0_i,
                        
                        i_number_of_mixer_0_i
                        
                        ):
    
    
    
    
    
    i_init_of_variables_0_i = r"""
    


i_list_of_v_counters_0_i = [0]


i_list_of_index_of_dimenssions_0_i = _____i_list_of_index_of_dimenssions_0_i_____


i_list_of_input_0_i = _____i_list_of_input_0_i_____

    
    
    """
    
    
    
    
    
    
    i_list_of_mix_1_i = i_list_of_mix_0_i.copy()
    
    
    i_list_of_result_0_i = []
    
    
    
    i_counter_0_i = 0
    
    while (i_counter_0_i < len(i_list_of_equal_0_i)):
        
        
        
        
        i_list_of_mix_1_i.clear()
        
        
        i_list_of_mix_1_i = i_list_of_mix_0_i.copy()
        
        
        
        i_content_0_i = i_init_of_variables_0_i
        
        
        
        
        i_content_0_i = i_content_0_i.replace("_____i_list_of_index_of_dimenssions_0_i_____", f"{i_counter_0_i}")
        
        
        i_content_0_i = i_content_0_i.replace("_____i_list_of_input_0_i_____", f"{i_list_of_input_0_i}")
        
        
        
        
        i_v_0_i = i_find_best_of_calcule_0_i(
                            
                            i_limit_length_to_recherche_0_i=i_limit_length_of_mix_0_i, 
                            
                            
                            i_init_of_variables_0_i=i_content_0_i,
                            
                            
                            i_list_of_mix_0_i=i_list_of_mix_1_i,
                            
                            
                            i_content_of_import_0_i=i_content_of_import_0_i,
                            
                            
                            i_command_to_run_a_file_in_python_0_i=i_command_to_run_a_file_in_python_0_i,
                            
                            
                            i_number_of_mixer_0_i=i_number_of_mixer_0_i
                            
                            
                            )
                            
        
        
        
        
        
        i_v_1_i = i_get_if_it_equal_0_i(
                                        
                                        i_var_0_i=i_list_of_equal_0_i[i_counter_0_i][1], 
                                        
                                        i_list_0_i=i_v_0_i[0], 
                                        
                                        i_function_to_use_0_i=i_function_to_use_0_i
                                        
                                        )
        
        
        i_list_of_result_0_i.append(i_v_1_i[0])
        
        
        
        
        
        
        i_counter_0_i += 1
        
        
        
        
    
    
    
    
    
    
    
    print(f"i_list_of_result_0_i = {i_list_of_result_0_i} .")
    
    
    
    
    i_var_0_i = i_get_commun_in_list_0_i(i_list_0_i=i_list_of_result_0_i)
    
    
    
    print(f"\n\n\n i_var_0_i = {i_var_0_i} .\n\n\n")
    
    
    
    
    return [i_var_0_i, i_list_of_result_0_i]
    
    
    
    
    
    
    
    
    






def i_get_list_of_equal_0_i(i_list_of_item_0_i):
    
    
    
    
    
    
    i_v_of_result_0_i = []
    
    i_v_of_list_of_input_0_i = []
    
    
    
    # the condition 
    
    if (len(i_list_of_item_0_i) >= 3):
        
        
        i_list_2_i = i_list_of_item_0_i
        
        
        i_v_of_list_of_input_0_i = []
        
        
        
        
        i_list_1_i = []
        
        
        
        
        
        i_list_0_i = []
        
        
        
        i_counter_0_i = 0
        
        
        while (i_counter_0_i < len(i_list_2_i[1])):
            
            
            i_counter_1_i = i_counter_0_i % len(i_list_2_i[0])
            
            
            
            i_list_0_i.append([i_counter_0_i, i_list_2_i[1][i_counter_0_i]])
            
            
            
            i_counter_0_i += 1
            
            
        
        
        
        i_v_of_list_of_input_0_i.append(i_list_2_i[0])
        
        
        
        i_list_1_i.append(i_list_0_i)
        
        
        
        
        
        i_counter_3_i = 2
        
        
        
        
        while (i_counter_3_i < len(i_list_2_i)):
        
            
            
            i_counter_2_i = 0
            
            
            i_tokenized_item_3_1_i = []
            
            
            while (i_counter_2_i < i_counter_3_i):
                
                
                i_tokenized_item_3_1_i += i_list_2_i[i_counter_2_i]
                
                
                i_counter_2_i += 1
                
            
            
            
            
            
            i_v_of_list_of_input_0_i.append(i_tokenized_item_3_1_i)
            
            
            i_list_0_i = []
            
            
            i_semaphor_number_0_i = 0
            
            
            
            i_counter_0_i = 0
            
            
            while (i_counter_0_i < len(i_list_2_i[i_counter_3_i])):
                
                
                i_token_0_i = -1
                
                
                i_counter_1_i = i_counter_0_i % len(i_tokenized_item_3_1_i) 
                
                
                i_list_0_i.append([i_counter_0_i, i_list_2_i[i_counter_3_i][i_counter_0_i]])
                
                
                
                i_counter_0_i += 1
                
                
            
            
            
            
            i_list_1_i.append(i_list_0_i)
            
            
            
            
            i_counter_3_i += 1
            
            
            
        
        
        
        i_v_of_result_0_i = i_list_1_i
        
        
        
        
        
    else:
        
        
        i_v_of_result_0_i = ["i_error_0_i"]
        
        
        i_v_of_list_of_input_0_i = ["i_error_1_i"]
        
        
        
    
    
    
    
    return [i_v_of_result_0_i, i_v_of_list_of_input_0_i]
    
    










def i_get_expretion_1_i(
                        
                        i_list_of_equal_0_i,
                        
                        i_list_of_input_0_i, 
                        
                        i_limit_length_of_mix_0_i, 
                        
                        i_list_of_mix_0_i,
                        
                        i_function_to_use_0_i,
                        
                        i_content_of_import_0_i,
                        
                        i_command_to_run_a_file_in_python_0_i,
                        
                        i_number_of_mixer_0_i
                        
                        
                        
                        ):
    
    
    
    
    '''
    
    
    i_list_of_equal_0_i : should be a list of list .
    
    
    i_list_of_input_0_i : should be a list of list .
    
    
    
    this should be : ( len(i_list_of_input_0_i) == len(i_list_of_equal_0_i) )
    
    
    
    you should chose the function that use the lowset memory . from the functions that are in the output .
    
    so your work will be simple .
    
    
    here is an Example of parametter :
        
        
        
        
        
        i_v_0_i = i_get_list_of_equal_0_i(i_list_of_item_0_i=i_list_0_i)
        
        
        i_list_of_equal_0_i = i_v_0_i[0]
        
        
        # you can put the maximum length of mix right here 
        
        i_limit_length_of_mix_0_i = 2
        
        
        i_list_of_input_0_i = i_v_0_i[1]
        
        
        i_list_of_mix_0_i = []
        
        
        i_function_to_use_0_i = int
        
        
        i_content_of_import_0_i = "import math"
        
        
        i_number_of_mixer_0_i = 0
        
        
        # i am will use this commad to test and produce an answer .
        
        # i will replace _____sys_executable_____ by sys.executable . and i will replace _____i_file_0_i_____ by the path of the file .
        
        
        
        i_command_to_run_a_file_in_python_0_i = "_____sys_executable_____ _____i_file_0_i_____"
        
        
        
        
    
    
    '''
    
    
    
    i_list_of_comparaison_0_i = []
    
    
    
    
    i_counter_0_i = 0
    
    
    while (i_counter_0_i < len(i_list_of_equal_0_i)):
        
        
        i_list_of_equal_1_i = i_list_of_equal_0_i[i_counter_0_i]
        
        
        i_list_of_input_1_i = i_list_of_input_0_i[i_counter_0_i]
        
        
        i_v_0_i = i_get_expretion_0_i(
                            
                            
                            i_list_of_equal_0_i=i_list_of_equal_1_i, 
                            
                            i_list_of_input_0_i=i_list_of_input_1_i, 
                            
                            i_limit_length_of_mix_0_i=i_limit_length_of_mix_0_i, 
                            
                            i_list_of_mix_0_i=i_list_of_mix_0_i,
                            
                            i_function_to_use_0_i=i_function_to_use_0_i,
                            
                            i_content_of_import_0_i=i_content_of_import_0_i,
                            
                            i_command_to_run_a_file_in_python_0_i=i_command_to_run_a_file_in_python_0_i,
                            
                            i_number_of_mixer_0_i=i_number_of_mixer_0_i
                            
                            
                            )
                            
                            
        
        
        
        
        
        
        i_v_1_i = i_get_commun_in_list_0_i(i_list_0_i=i_v_0_i[1])
        
        
        
        
        i_list_of_comparaison_0_i.append(i_v_1_i[0][0])
        
        
        
        
        i_counter_0_i += 1
        
        
    
    
    
    
    
    print(f"i_list_of_comparaison_0_i = {i_list_of_comparaison_0_i} .")
    
    
    
    
    i_v_of_result_0_i = []
    
    
    i_counter_0_i = 0
    
    
    if (i_counter_0_i < len(i_list_of_comparaison_0_i)):
        
        
        
        i_v_0_i = i_list_of_comparaison_0_i[i_counter_0_i]
        
        
        i_counter_1_i = 0
        
        
        while (i_counter_1_i < len(i_v_0_i)):
            
            
            i_v_1_i = i_v_0_i[i_counter_1_i]
            
            
            i_semaphore_of_add_0_i = True
            
            
            i_counter_2_i = 0
            
            while (i_counter_2_i < len(i_list_of_comparaison_0_i)):
                
                
                if ( not ( i_v_1_i in i_list_of_comparaison_0_i[i_counter_2_i] )):
                    
                    
                    i_semaphore_of_add_0_i = False
                    
                
                i_counter_2_i += 1
                
                
            
            
            
            
            if (i_semaphore_of_add_0_i == True):
                
                
                i_v_of_result_0_i.append(i_v_1_i)
                
                
                
            
            
            
            
            
            
            i_counter_1_i += 1
            
            
            
        
        
        
        i_counter_0_i += 1
        
        
    
    
    
    
    
    
    
    print(f"\n\n\n i_v_of_result_0_i = {i_v_of_result_0_i} .\n\n\n")
    
    
    
    return [i_v_of_result_0_i]
    
    
    
    
    
    
    
    
    
    








def i_get_expretion_2_i(
                        
                        i_list_of_equal_0_i, 
                        
                        i_list_of_input_0_i, 
                        
                        i_limit_length_of_mix_0_i, 
                        
                        i_list_of_mix_0_i, 
                        
                        i_function_to_use_0_i, 
                        
                        i_content_of_import_0_i,
                        
                        i_command_to_run_a_file_in_python_0_i,
                        
                        i_number_of_mixer_0_i
                        
                        ):
    
    
    
    
    
    i_init_of_variables_0_i = r"""
    


i_list_of_v_counters_0_i = [0]


i_list_of_index_of_dimenssions_0_i = _____i_list_of_index_of_dimenssions_0_i_____


i_list_of_input_0_i = _____i_list_of_input_0_i_____

    
    
    """
    
    
    
    
    
    
    i_list_of_mix_1_i = i_list_of_mix_0_i.copy()
    
    
    i_list_of_result_0_i = []
    
    
    
    i_counter_0_i = 0
    
    while (i_counter_0_i < len(i_list_of_equal_0_i)):
        
        
        
        
        i_list_of_mix_1_i.clear()
        
        
        i_list_of_mix_1_i = i_list_of_mix_0_i.copy()
        
        
        
        i_content_0_i = i_init_of_variables_0_i
        
        
        
        
        i_content_0_i = i_content_0_i.replace("_____i_list_of_index_of_dimenssions_0_i_____", f"{i_list_of_equal_0_i[i_counter_0_i][0]}")
        
        
        i_content_0_i = i_content_0_i.replace("_____i_list_of_input_0_i_____", f"{i_list_of_input_0_i}")
        
        
        
        
        i_v_0_i = i_find_best_of_calcule_0_i(
                            
                            i_limit_length_to_recherche_0_i=i_limit_length_of_mix_0_i, 
                            
                            
                            i_init_of_variables_0_i=i_content_0_i,
                            
                            
                            i_list_of_mix_0_i=i_list_of_mix_1_i,
                            
                            
                            i_content_of_import_0_i=i_content_of_import_0_i,
                            
                            
                            i_command_to_run_a_file_in_python_0_i=i_command_to_run_a_file_in_python_0_i,
                            
                            
                            i_number_of_mixer_0_i=i_number_of_mixer_0_i
                            
                            
                            )
                            
        
        
        
        
        
        i_v_1_i = i_get_if_it_equal_0_i(
                                        
                                        i_var_0_i=i_list_of_equal_0_i[i_counter_0_i][1], 
                                        
                                        i_list_0_i=i_v_0_i[0], 
                                        
                                        i_function_to_use_0_i=i_function_to_use_0_i
                                        
                                        )
        
        
        i_list_of_result_0_i.append(i_v_1_i[0])
        
        
        
        
        
        
        i_counter_0_i += 1
        
        
        
        
    
    
    
    
    
    
    
    print(f"i_list_of_result_0_i = {i_list_of_result_0_i} .")
    
    
    
    
    i_var_0_i = i_get_commun_in_list_0_i(i_list_0_i=i_list_of_result_0_i)
    
    
    
    print(f"\n\n\n i_var_0_i = {i_var_0_i} .\n\n\n")
    
    
    
    
    return [i_var_0_i, i_list_of_result_0_i]
    
    
    
    
    
    
    
    
    











def i_get_expretion_3_i(
                        
                        i_list_of_equal_0_i,
                        
                        i_list_of_input_0_i, 
                        
                        i_limit_length_of_mix_0_i, 
                        
                        i_list_of_mix_0_i,
                        
                        i_function_to_use_0_i,
                        
                        i_content_of_import_0_i,
                        
                        i_command_to_run_a_file_in_python_0_i,
                        
                        i_number_of_mixer_0_i
                        
                        
                        
                        ):
    
    
    
    
    '''
    
    
    i_list_of_equal_0_i : should be a list of list .
    
    
    i_list_of_input_0_i : should be a list of list .
    
    
    
    this should be : ( len(i_list_of_input_0_i) == len(i_list_of_equal_0_i) )
    
    
    
    you should chose the function that use the lowset memory . from the functions that are in the output .
    
    so your work will be simple .
    
    
    
    
    '''
    
    
    
    i_list_of_comparaison_0_i = []
    
    
    
    
    i_counter_0_i = 0
    
    
    while (i_counter_0_i < len(i_list_of_equal_0_i)):
        
        
        i_list_of_equal_1_i = i_list_of_equal_0_i[i_counter_0_i]
        
        
        i_list_of_input_1_i = i_list_of_input_0_i[i_counter_0_i]
        
        
        i_v_0_i = i_get_expretion_2_i(
                            
                            
                            i_list_of_equal_0_i=i_list_of_equal_1_i, 
                            
                            i_list_of_input_0_i=i_list_of_input_1_i, 
                            
                            i_limit_length_of_mix_0_i=i_limit_length_of_mix_0_i, 
                            
                            i_list_of_mix_0_i=i_list_of_mix_0_i,
                            
                            i_function_to_use_0_i=i_function_to_use_0_i,
                            
                            i_content_of_import_0_i=i_content_of_import_0_i,
                            
                            i_command_to_run_a_file_in_python_0_i=i_command_to_run_a_file_in_python_0_i,
                            
                            i_number_of_mixer_0_i=i_number_of_mixer_0_i
                            
                            
                            )
                            
                            
        
        
        
        
        
        
        i_v_1_i = i_get_commun_in_list_0_i(i_list_0_i=i_v_0_i[1])
        
        
        
        
        i_list_of_comparaison_0_i.append(i_v_1_i[0][0])
        
        
        
        
        i_counter_0_i += 1
        
        
    
    
    
    
    
    print(f"i_list_of_comparaison_0_i = {i_list_of_comparaison_0_i} .")
    
    
    
    
    i_v_of_result_0_i = []
    
    
    i_counter_0_i = 0
    
    
    if (i_counter_0_i < len(i_list_of_comparaison_0_i)):
        
        
        
        i_v_0_i = i_list_of_comparaison_0_i[i_counter_0_i]
        
        
        i_counter_1_i = 0
        
        
        while (i_counter_1_i < len(i_v_0_i)):
            
            
            i_v_1_i = i_v_0_i[i_counter_1_i]
            
            
            i_semaphore_of_add_0_i = True
            
            
            i_counter_2_i = 0
            
            while (i_counter_2_i < len(i_list_of_comparaison_0_i)):
                
                
                if ( not ( i_v_1_i in i_list_of_comparaison_0_i[i_counter_2_i] )):
                    
                    
                    i_semaphore_of_add_0_i = False
                    
                
                i_counter_2_i += 1
                
                
            
            
            
            
            if (i_semaphore_of_add_0_i == True):
                
                
                i_v_of_result_0_i.append(i_v_1_i)
                
                
                
            
            
            
            
            
            
            i_counter_1_i += 1
            
            
            
        
        
        
        i_counter_0_i += 1
        
        
    
    
    
    
    
    
    
    print(f"\n\n\n i_v_of_result_0_i = {i_v_of_result_0_i} .\n\n\n")
    
    
    
    return [i_v_of_result_0_i]
    
    
    
    
    
    
    
    
    
    






if __name__ == "__main__":
    
    
    
    
    import time
    
    
    
    i_t_0_i = time.time()
    
    
    
    
    
    '''
    
    
    i_list_of_equal_0_i : should be a list of list .
    
    
    i_list_of_input_0_i : should be a list of list .
    
    
    
    this should be : ( len(i_list_of_input_0_i) == len(i_list_of_equal_0_i) )
    
    
    
    '''
    
    
    
    i_list_0_i = [
                
                [0, 1, 2],
                
                
                [0, 1, 2],
                
                
                [0, 1, 2],
                
                
                [0, 1, 2],
                
                
                
                
                
                ]
    
    
    
    i_v_0_i = i_get_list_of_equal_0_i(i_list_of_item_0_i=i_list_0_i)
    
    
    i_list_of_equal_0_i = i_v_0_i[0]
    
    
    # you can put the maximum length of mix right here 
    
    i_limit_length_of_mix_0_i = 2
    
    
    i_list_of_input_0_i = i_v_0_i[1]
    
    
    i_list_of_mix_0_i = []
    
    
    i_function_to_use_0_i = int
    
    
    i_content_of_import_0_i = "import math"
    
    
    i_number_of_mixer_0_i = 0
    
    
    
    # i am will use this commad to test and produce an answer .
    
    # i will replace _____sys_executable_____ by sys.executable . and i will replace _____i_file_0_i_____ by the path of the file .
    
    i_command_to_run_a_file_in_python_0_i = "_____sys_executable_____ _____i_file_0_i_____"
    
    
    
    i_var_0_i = i_get_expretion_1_i(
                        
                        i_list_of_equal_0_i=i_list_of_equal_0_i, 
                        
                        i_list_of_input_0_i=i_list_of_input_0_i, 
                        
                        i_limit_length_of_mix_0_i=i_limit_length_of_mix_0_i, 
                        
                        i_list_of_mix_0_i=i_list_of_mix_0_i,
                        
                        i_function_to_use_0_i=i_function_to_use_0_i,
                        
                        i_content_of_import_0_i=i_content_of_import_0_i,
                        
                        i_command_to_run_a_file_in_python_0_i=i_command_to_run_a_file_in_python_0_i,
                        
                        i_number_of_mixer_0_i=i_number_of_mixer_0_i
                        
                        )
                        
                        
    
    
    
    
    print(f"i_var_0_i = {i_var_0_i} .")
    
    
    
    i_t_1_i = time.time()
    
    
    
    i_time_0_i = i_t_1_i - i_t_0_i
    
    
    
    
    print(f"\n\n i_time_0_i = {i_time_0_i} second .\n\n")
    
    
    
    
    
    


















