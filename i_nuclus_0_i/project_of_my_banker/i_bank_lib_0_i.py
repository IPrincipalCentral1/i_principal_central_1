















'''


comment :
    
    
    function_0 :
        
        
        create_personal_account
        
        
    function_1 : 
        
        
        create_new_account_of_amount
        
    
    function_2 : 
        
        
        affect_amount_to_the_account_with_a_specific_unity
        
        
        
    function_3 :
        
        
        add_amount_to_the_account_with_a_specific_unity
        
        
                
    function_4 :
        
        
        substrut_amount_to_the_account_with_a_specific_unity
        
    
    function_5 :
        
        
        transfer_amount_from_an_account_to_another_with_gain
        
        
    function_6 :
        
                    
        making_the_mesurment_between_unitys
        
    
    function_7 :
        
        
        transforming_from_a_unity_to_another
        
        
    function_8 :
        
        
        from_file_into_the_list
        
        
    function_9 :
        
        
        print_into_file
        
        
    function_10 : 
        
        
        read_amount_to_the_account_with_a_specific_unity
        
    
    function_11 : 
        
        
        generate_new_identificator
        
    
'''









import i_math_i_am_i_0









class i_bank_0_i():
    
    
    def __init__(self):
        
        
        
        self.i_core_of_bank_0_i = {}
        
        
    
    
    
    
    def i_check_identificator_0_i(self, i_identificator_0_i):
        
        
        
        
        i_semaphor_of_catch_duplication_0_i = False
        
        
        
        i_counter_0_i = 0
        
        while (i_counter_0_i < len(self.i_core_of_bank_0_i["i_bank_0_i"])):
            
            if (self.i_core_of_bank_0_i["i_bank_0_i"][i_counter_0_i]["i_identificator_0_i"] == i_identificator_0_i):
                
                
                i_semaphor_of_catch_duplication_0_i = True
                
                
                break
                
                
            
            i_counter_0_i += 1
            
            
            
        
        
        
        return [i_semaphor_of_catch_duplication_0_i]
        
        
        
        
        
    
    
    
    
    def i_find_a_new_identificator_0_i(self):
        
        
        
        
        
        i_semaphor_of_catch_existance_0_i = True
        
        
        i_counter_1_i = -1
        
        
        while (i_semaphor_of_catch_existance_0_i == True):
            
            
            i_counter_1_i += 1
            
            
            
            i_semaphor_of_catch_existance_0_i = False
            
            
            i_counter_0_i = 0
            
            while (i_counter_0_i < len(self.i_core_of_bank_0_i["i_bank_0_i"])):
                
                if (self.i_core_of_bank_0_i["i_bank_0_i"][i_counter_0_i]["i_identificator_0_i"] == i_counter_1_i):
                    
                    
                    i_semaphor_of_catch_existance_0_i = True
                    
                    
                    break
                    
                    
                
                i_counter_0_i += 1
                
                
                
            
            
            
            
            
        
        
        i_new_identificator_0_i = i_counter_1_i
        
        
        
        return [i_new_identificator_0_i]
        
        
        
        
    
    
    
    def i_create_personal_account_0_i(
                                        self,
                                        
                                        
                                        i_identificator_0_i ,
                                        
                                        i_name_of_user_0_i ,
                                        
                                        i_pass_word_0_i ,
                                        
                                        
                                        ):
        
        
        
        
        
        i_var_of_resulted_reaction_0_i = [False, "i_success_0_i"]
        
        
        
        
        if (not ( "i_bank_0_i" in self.i_core_of_bank_0_i ) ):
            
            self.i_core_of_bank_0_i = {"i_bank_0_i" : []}
            
        
        
        
        
        
        i_v_0_i = self.i_check_identificator_0_i(i_identificator_0_i=i_identificator_0_i)
        
        
        if (i_v_0_i[0] == False):
            
            
            
            
            # section of adding the account 
            
            
            
            self.i_core_of_bank_0_i["i_bank_0_i"].append({
                                                            
                                                            
                                                            
                                                            "i_identificator_0_i" : i_identificator_0_i ,
                                                            
                                                            "i_name_of_user_0_i" : i_name_of_user_0_i ,
                                                            
                                                            "i_pass_word_0_i" : i_pass_word_0_i ,
                                                            
                                                            
                                                            "i_money_0_i" : [] 
                                                            
                                                            
                                                            })
            
            
        else:
            
            
            i_var_of_resulted_reaction_0_i = [True, "Error : duplication of identificator found ."]
            
            
            
            
        
        
        
        
        
        
        return [i_var_of_resulted_reaction_0_i]
        
        
    
    
    
    
    









def i_main_0_i():
    
    
    i_class_of_bank_0_i = i_bank_0_i()
    
    
    print(f"i_hello_0_i . i_class_of_bank_0_i.i_core_of_bank_0_i = {i_class_of_bank_0_i.i_core_of_bank_0_i} .")
    
    
    
    
    
    
    i_v_0_i = i_class_of_bank_0_i.i_create_personal_account_0_i(
                                                        
                                                        
                                                        i_identificator_0_i=0 ,
                                                        
                                                        i_name_of_user_0_i="Name of user 1" ,
                                                        
                                                        i_pass_word_0_i="pass_word_1" ,
                                                        
                                                        
                                                        
                                                        
                                                        )
    
    
    
    print(f"i_hello_2_i . i_v_0_i = {i_v_0_i} .")
    
    
    
    i_v_0_i = i_class_of_bank_0_i.i_create_personal_account_0_i(
                                                        
                                                        
                                                        i_identificator_0_i=3 ,
                                                        
                                                        i_name_of_user_0_i="Name of user 2" ,
                                                        
                                                        i_pass_word_0_i="pass_word_2" ,
                                                        
                                                        
                                                        
                                                        
                                                        )
    
    
    print(f"i_hello_2_i . i_v_0_i = {i_v_0_i} .")
    
    
    i_v_0_i = i_class_of_bank_0_i.i_create_personal_account_0_i(
                                                        
                                                        
                                                        i_identificator_0_i=3 ,
                                                        
                                                        i_name_of_user_0_i="Name of user 2" ,
                                                        
                                                        i_pass_word_0_i="pass_word_2" ,
                                                        
                                                        
                                                        
                                                        
                                                        )
    
    
    print(f"i_hello_2_i . i_v_0_i = {i_v_0_i} .")
    
    
    i_new_identificator_0_i = i_class_of_bank_0_i.i_find_a_new_identificator_0_i()
    
    
    i_new_identificator_0_i = i_new_identificator_0_i[0]
    
    
    i_v_0_i = i_class_of_bank_0_i.i_create_personal_account_0_i(
                                                        
                                                        
                                                        i_identificator_0_i=i_new_identificator_0_i ,
                                                        
                                                        i_name_of_user_0_i="Name of user 2" ,
                                                        
                                                        i_pass_word_0_i="pass_word_2" ,
                                                        
                                                        
                                                        
                                                        
                                                        )
    
    
    print(f"i_hello_2_i . i_v_0_i = {i_v_0_i} .")
    
    
    
    
    print(f"i_hello_1_i . i_class_of_bank_0_i.i_core_of_bank_0_i = {i_class_of_bank_0_i.i_core_of_bank_0_i} .")
    
    
    
    





if __name__ == "__main__":
    
    
    
    i_main_0_i()
    
    
    
    


















