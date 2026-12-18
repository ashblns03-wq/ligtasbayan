# ==========================================
# LIGTASBAYAN - MAIN PROGRAM
# ==========================================

# Keeps the program running until the user chooses to exit.
running = True

# Main program loop that displays the menu repeatedly.
while running:

    # Display the main menu of LigtasBayan.
    print("\n================================")
    print("      LIGTASBAYAN")
    print("================================")
    print("1) Rainfall Measurement")
    print("2) Flood Risk Measurement")
    print("3) View Emergency Contacts")
    print("4) Exit")

    # Ask the user to choose an option from the main menu.
    choice = input("\nChoose an Option: ")

    # ==========================================
    # 1. RAINFALL MEASUREMENT
    # ==========================================

    # Executes the rainfall measurement feature.
    if choice == "1":

        # Controls the rainfall submenu and stores the current warning level.
        submenu = True
        warning_level = ""

        # Keeps the rainfall submenu running until the user goes back.
        while submenu:

            # Display the rainfall measurement submenu.
            print("\n================================")
            print("       RAINFALL MEASUREMENT")
            print("================================")
            print("1) Input Rainfall Measurement")
            print("2) View Safety Reminders")
            print("3) Back to Main Menu")

            # Ask the user to select an option.
            sub_choice = input("\nChoose an Option: ")

            # ------------------------------------------
            # 1.1 INPUT RAINFALL MEASUREMENT
            # ------------------------------------------

            # Allows the user to enter the rainfall measurement.
            if sub_choice == "1":

                rainfall_input = input("\nEnter rainfall measurement (in mm): ")

                # Checks if the input contains a valid positive number.
                if rainfall_input.replace(".", "", 1).isdigit():

                    # Converts the rainfall input from string to float.
                    rainfall = float(rainfall_input)

                    # Determines the rainfall warning level.
                    if rainfall >= 30:

                        # Assigns Red Warning for rainfall of 30 mm or higher.
                        warning_level = "Red"

                        print("\n================================")
                        print("RED  WARNING")
                        print("TORRENTIAL RAINFALL")
                        print("================================")
                        print("Heavy rainfall detected!")
                        print("Prepare for possible flooding.")

                    elif rainfall >= 15:

                        # Assigns Orange Warning for rainfall of 15 mm to below 30 mm.
                        warning_level = "Orange"

                        print("\n================================")
                        print("ORANGE  WARNING")
                        print("INTENSE RAINFALL")
                        print("================================")
                        print("Intense rainfall detected!")
                        print("Be prepared for possible flooding.")

                    else:

                        # Assigns Yellow Warning for rainfall below 15 mm.
                        warning_level = "Yellow"

                        print("\n================================")
                        print("YELLOW  WARNING")
                        print("MODERATE RAINFALL")
                        print("================================")
                        print("Moderate rainfall detected!")
                        print("Monitor weather updates.")

                else:

                    # Resets the warning level if the user enters invalid input.
                    warning_level = ""
                    print("\nInvalid input! Please enter a valid positive number.")

            # ------------------------------------------
            # 1.2 VIEW RAINFALL SAFETY REMINDERS
            # ------------------------------------------

            # Displays safety reminders depending on the rainfall warning level.
            elif sub_choice == "2":

                # Checks if the user has already entered a rainfall measurement.
                if warning_level == "":

                    print("\nPlease measure the rainfall first.")

                # Displays safety reminders for Red Warning.
                elif warning_level == "Red":

                    print("\n================================")
                    print("RED WARNING SAFETY REMINDERS")
                    print("================================")

                    # Safety actions to follow during Red Warning.
                    print("\nWHAT TO DO:")
                    print("- Evacuate when instructed by authorities.")
                    print("- Stay away from rivers and flood-prone areas.")
                    print("- Monitor official weather announcements.")

                    # Important emergency supplies to prepare.
                    print("\nWHAT TO BRING:")
                    print("- Emergency go-bag.")
                    print("- Drinking water and food.")
                    print("- First-aid kit and medicines.")
                    print("- Flashlight and batteries.")
                    print("- Important documents.")

                    # Recommended safe locations.
                    print("\nWHERE TO GO:")
                    print("- Nearest designated evacuation center.")
                    print("- Higher ground when flooding occurs.")

                # Displays safety reminders for Orange Warning.
                elif warning_level == "Orange":

                    print("\n================================")
                    print("ORANGE WARNING SAFETY REMINDERS")
                    print("================================")

                    # Safety actions to follow during Orange Warning.
                    print("\nWHAT TO DO:")
                    print("- Prepare for possible evacuation.")
                    print("- Avoid crossing flooded roads.")
                    print("- Monitor weather and flood updates.")

                    # Important emergency supplies to prepare.
                    print("\nWHAT TO BRING:")
                    print("- Drinking water and ready-to-eat food.")
                    print("- First-aid kit.")
                    print("- Flashlight and batteries.")
                    print("- Important documents.")

                    # Recommended safe locations.
                    print("\nWHERE TO GO:")
                    print("- Identify the nearest evacuation center.")
                    print("- Stay in a safe and elevated location.")
                    print("- Avoid rivers and waterways.")

                # Displays safety reminders for Yellow Warning.
                elif warning_level == "Yellow":

                    print("\n================================")
                    print("YELLOW WARNING SAFETY REMINDERS")
                    print("================================")

                    # Safety actions to follow during Yellow Warning.
                    print("\nWHAT TO DO:")
                    print("- Monitor PAGASA weather updates through official news, radio, or social media.")
                    print("- Stay indoors if possible and avoid unnecessary travel. ")
                    print("- Be ready to evacuate if your barangay officials advise you.")

                    # Important emergency supplies to prepare.
                    print("\nWHAT TO BRING:")
                    print("- Drinking water.")
                    print("- Flashlight.")
                    print("- First-aid kit.")
                    print("- Important documents.")

                    # Recommended safe locations.
                    print("\nWHERE TO GO:")
                    print("- Identify nearby safe locations.")
                    print("- Know the nearest evacuation center.")
                    print("- Stay away from drainage canals and rivers.")

                # Provides an option to return to the rainfall submenu.
                print("\n1) Back")
                back = input("Choose an Option: ")

                # Returns to the rainfall submenu if the user selects 1.
                if back == "1":
                    continue

                else:
                    print("Invalid choice. Returning to Rainfall Menu.")

            # ------------------------------------------
            # 1.3 BACK TO MAIN MENU
            # ------------------------------------------

            # Stops the rainfall submenu and returns to the main menu.
            elif sub_choice == "3":

                submenu = False

            # Handles invalid rainfall submenu selections.
            else:

                print("\nInvalid choice! Please try again.")

    # ==========================================
    # 2. FLOOD RISK MEASUREMENT
    # ==========================================

    # Executes the flood risk measurement feature.
    elif choice == "2":

        # Controls the flood submenu and stores the current flood risk level.
        flood_menu = True
        flood_level = ""

        # Keeps the flood submenu running until the user goes back.
        while flood_menu:

            # Display the flood risk measurement submenu.
            print("\n================================")
            print("       FLOOD RISK MEASUREMENT")
            print("================================")
            print("1) Input Flood Measurement")
            print("2) View Safety Reminders")
            print("3) Back to Main Menu")

            # Ask the user to select an option.
            flood_choice = input("\nChoose an Option: ")

            # ------------------------------------------
            # 2.1 INPUT FLOOD MEASUREMENT
            # ------------------------------------------

            # Allows the user to enter the flood depth measurement.
            if flood_choice == "1":

                flood_input = input("\nEnter flood depth measurement (in mm): ")

                # Checks if the input contains a valid positive number.
                if flood_input.replace(".", "", 1).isdigit():

                    # Converts the flood depth input from string to float.
                    flood = float(flood_input)

                    # Determines the flood risk level based on the measurement.
                    if flood >= 60:

                        # Assigns Severe Risk for flood depth of 60 mm or higher.
                        flood_level = "Severe"

                        print("\n================================")
                        print("SEVERE / EXTREME FLOOD RISK")
                        print("================================")
                        print("Dangerous flood levels detected!")
                        print("Evacuate immediately when instructed.")

                    elif flood >= 31:

                        # Assigns High Risk for flood depth of 31 mm to below 60 mm.
                        flood_level = "High"

                        print("\n================================")
                        print("HIGH FLOOD RISK")
                        print("================================")
                        print("High flood levels detected!")
                        print("Prepare for possible evacuation.")

                    elif flood >= 16:

                        # Assigns Moderate Risk for flood depth of 16 mm to 30 mm.
                        flood_level = "Moderate"

                        print("\n================================")
                        print("MODERATE FLOOD RISK")
                        print("================================")
                        print("Moderate flood levels detected!")
                        print("Stay alert and monitor flood conditions.")

                    else:

                        # Assigns Low Risk for flood depth below 16 mm.
                        flood_level = "Low"

                        print("\n================================")
                        print("LOW FLOOD RISK")
                        print("================================")
                        print("Low flood levels detected.")
                        print("Continue monitoring the surroundings.")

                else:

                    # Resets the flood risk level if the input is invalid.
                    flood_level = ""
                    print("\nInvalid input! Please enter a valid positive number.")

            # ------------------------------------------
            # 2.2 VIEW FLOOD SAFETY REMINDERS
            # ------------------------------------------

            # Displays safety reminders depending on the flood risk level.
            elif flood_choice == "2":

                # Checks if the user has already entered a flood measurement.
                if flood_level == "":

                    print("\nPlease measure the flood depth first.")

                # Displays safety reminders for Severe Flood Risk.
                elif flood_level == "Severe":

                    print("\n================================")
                    print("SEVERE / EXTREME FLOOD REMINDERS")
                    print("================================")

                    # Safety actions to follow during Severe Flood Risk.
                    print("\nWHAT TO DO:")
                    print("- Evacuate immediately when instructed.")
                    print("- Avoid walking or driving through floodwaters.")
                    print("- Follow emergency announcements.")

                    # Important emergency supplies to prepare.
                    print("\nWHAT TO BRING:")
                    print("- Emergency go-bag.")
                    print("- Drinking water and food.")
                    print("- First-aid kit and medicines.")
                    print("- Flashlight and batteries.")
                    print("- Important documents.")

                    # Recommended safe locations.
                    print("\nWHERE TO GO:")
                    print("- Nearest designated evacuation center.")
                    print("- Higher and safer ground.")

                # Displays safety reminders for High Flood Risk.
                elif flood_level == "High":

                    print("\n================================")
                    print("HIGH FLOOD RISK REMINDERS")
                    print("================================")

                    # Safety actions to follow during High Flood Risk.
                    print("\nWHAT TO DO:")
                    print("- Prepare for possible evacuation.")
                    print("- Move important belongings to higher places.")
                    print("- Avoid flooded streets and waterways.")

                    # Important emergency supplies to prepare.
                    print("\nWHAT TO BRING:")
                    print("- Drinking water and food.")
                    print("- First-aid kit.")
                    print("- Flashlight and batteries.")
                    print("- Important documents.")

                    # Recommended safe locations.
                    print("\nWHERE TO GO:")
                    print("- Identify the nearest evacuation center.")
                    print("- Stay in elevated and safe locations.")

                # Displays safety reminders for Moderate Flood Risk.
                elif flood_level == "Moderate":

                    print("\n================================")
                    print("MODERATE FLOOD RISK REMINDERS")
                    print("================================")

                    # Safety actions to follow during Moderate Flood Risk.
                    print("\nWHAT TO DO:")
                    print("- Monitor changes in flood levels.")
                    print("- Avoid flood-prone areas.")
                    print("- Prepare emergency supplies.")

                    # Important emergency supplies to prepare.
                    print("\nWHAT TO BRING:")
                    print("- Drinking water.")
                    print("- Flashlight.")
                    print("- First-aid kit.")
                    print("- Important documents.")

                    # Recommended safe locations.
                    print("\nWHERE TO GO:")
                    print("- Identify nearby safe locations.")
                    print("- Know the nearest evacuation center.")

                # Displays safety reminders for Low Flood Risk.
                elif flood_level == "Low":

                    print("\n================================")
                    print("LOW FLOOD RISK REMINDERS")
                    print("================================")

                    # Safety actions to follow during Low Flood Risk.
                    print("\nWHAT TO DO:")
                    print("- Continue monitoring flood conditions.")
                    print("- Keep drainage areas clear.")
                    print("- Stay updated with weather announcements.")

                    # Important emergency supplies to prepare.
                    print("\nWHAT TO BRING:")
                    print("- Drinking water.")
                    print("- Flashlight.")
                    print("- Basic first-aid supplies.")

                    # Recommended safe locations.
                    print("\nWHERE TO GO:")
                    print("- Remain in a safe location.")
                    print("- Identify nearby elevated areas.")

                # Provides an option to return to the flood submenu.
                print("\n1) Back")
                back = input("Choose an Option: ")

                # Returns to the flood submenu if the user selects 1.
                if back == "1":
                    continue

                else:
                    print("Invalid choice. Returning to Flood Menu.")

            # ------------------------------------------
            # 2.3 BACK TO MAIN MENU
            # ------------------------------------------

            # Stops the flood submenu and returns to the main menu.
            elif flood_choice == "3":

                flood_menu = False

            # Handles invalid flood submenu selections.
            else:

                print("\nInvalid choice! Please try again.")

    # ==========================================
    # 3. EMERGENCY HOTLINES
    # ==========================================

    # Executes the emergency hotline feature.
    elif choice == "3":

        # Controls the emergency hotline menu.
        emergency_menu = True

        # Keeps the municipality list open until the user returns to the main menu.
        while emergency_menu:

            # Display the list of Bulacan municipalities.
            print("\n================================")
            print("       EMERGENCY HOTLINES")
            print("================================")
            print("1) Angat")
            print("2) Balagtas")
            print("3) Baliwag")
            print("4) Bocaue")
            print("5) Bulakan")
            print("6) Bustos")
            print("7) Calumpit")
            print("8) Doña Remedios Trinidad")
            print("9) Guiguinto")
            print("10) Hagonoy")
            print("11) Marilao")
            print("12) Norzagaray")
            print("13) Obando")
            print("14) Pandi")
            print("15) Paombong")
            print("16) Plaridel")
            print("17) Pulilan")
            print("18) San Ildefonso")
            print("19) San Miguel")
            print("20) San Rafael")
            print("21) Santa Maria")
            print("22) Back to Main Menu")

            # Ask the user to choose their municipality.
            emergency_choice = input("\nChoose your Municipality: ")

            # ------------------------------------------
            # 3.1 ANGAT EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Angat.
            if emergency_choice == "1":

                municipality = "Angat"
                rescue = "0923-926-3393"
                police = "0998-598-5373"
                fire = "0915-055-7981"
                additional = "Municipal Health: 0922-278-1017"

            # ------------------------------------------
            # 3.2 BALAGTAS EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Balagtas.
            elif emergency_choice == "2":

                municipality = "Balagtas"
                rescue = "0938-959-5273 / 0906-237-2616"
                police = "044-769-9829 / 0998-598-5374"
                fire = "0925-734-8169"
                additional = "Municipal Health: 0961-509-6828"

            # ------------------------------------------
            # 3.3 BALIWAG EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Baliwag.
            elif emergency_choice == "3":

                municipality = "Baliwag"
                rescue = "044-766-6055"
                police = "0933-876-5386 / 0998-589-5375"
                fire = "0942-352-7440"
                additional = "Public Assistance: 0917-505-7827"

            # ------------------------------------------
            # 3.4 BOCAUE EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Bocaue.
            elif emergency_choice == "4":

                municipality = "Bocaue"
                rescue = "044-692-1234"
                police = "044-692-7998"
                fire = "044-692-7996"
                additional = "Provincial directory contact numbers"

            # ------------------------------------------
            # 3.5 BULAKAN EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Bulakan.
            elif emergency_choice == "5":

                municipality = "Bulakan"
                rescue = "044-792-0767"
                police = "044-792-0300"
                fire = "044-668-2831"
                additional = "Provincial directory contact numbers"

            # ------------------------------------------
            # 3.6 BUSTOS EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Bustos.
            elif emergency_choice == "6":

                municipality = "Bustos"
                rescue = "044-617-1417"
                police = "044-617-7998"
                fire = "044-617-7996"
                additional = "Provincial directory contact numbers"

            # ------------------------------------------
            # 3.7 CALUMPIT EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Calumpit.
            elif emergency_choice == "7":

                municipality = "Calumpit"
                rescue = "044-675-1892"
                police = "044-675-7998"
                fire = "044-675-2760"
                additional = "Provincial directory contact numbers"

            # ------------------------------------------
            # 3.8 DOÑA REMEDIOS TRINIDAD EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Doña Remedios Trinidad.
            elif emergency_choice == "8":

                municipality = "Doña Remedios Trinidad"
                rescue = "0956-679-6848"
                police = "0998-598-5379"
                fire = "0926-281-0638"
                additional = "MDRRMO - DRT"

            # ------------------------------------------
            # 3.9 GUIGUINTO EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Guiguinto.
            elif emergency_choice == "9":

                municipality = "Guiguinto"
                rescue = "044-794-1664"
                police = "044-794-0033"
                fire = "044-690-7957"
                additional = "BFP Mobile: 0932-236-4408"

            # ------------------------------------------
            # 3.10 HAGONOY EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Hagonoy.
            elif emergency_choice == "10":

                municipality = "Hagonoy"
                rescue = "044-793-5378 / 793-5811"
                police = "044-793-0018"
                fire = "044-793-2018"
                additional = "BFP Mobile: 0915-029-5184"

            # ------------------------------------------
            # 3.11 MARILAO EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Marilao.
            elif emergency_choice == "11":

                municipality = "Marilao"
                rescue = "0969-462-2952"
                police = "0998-598-5385"
                fire = "0920-940-8181"
                additional = "Command Center: 0925-888-1111"

            # ------------------------------------------
            # 3.12 NORZAGARAY EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Norzagaray.
            elif emergency_choice == "12":

                municipality = "Norzagaray"
                rescue = "0905-247-0355"
                police = "0998-598-5388"
                fire = "0917-159-5831"
                additional = "Municipal Hospital: 0962-838-1966"

            # ------------------------------------------
            # 3.13 OBANDO EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Obando.
            elif emergency_choice == "13":

                municipality = "Obando"
                rescue = "02-292-2043"
                police = "02-292-2043"
                fire = "02-299-7996"
                additional = "BFP Mobile: 0906-186-5421"

            # ------------------------------------------
            # 3.14 PANDI EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Pandi.
            elif emergency_choice == "14":

                municipality = "Pandi"
                rescue = "044-914-0066"
                police = "044-661-2190"
                fire = "044-661-7996"
                additional = "BFP Mobile: 0977-802-3241"

            # ------------------------------------------
            # 3.15 PAOMBONG EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Paombong.
            elif emergency_choice == "15":

                municipality = "Paombong"
                rescue = "044-665-1522"
                police = "044-665-7998"
                fire = "044-665-7996"
                additional = "Provincial directory contact numbers"

            # ------------------------------------------
            # 3.16 PLARIDEL EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Plaridel.
            elif emergency_choice == "16":

                municipality = "Plaridel"
                rescue = "044-670-2673"
                police = "044-795-0057"
                fire = "044-670-7996"
                additional = "BFP Mobile: 0943-463-0279"

            # ------------------------------------------
            # 3.17 PULILAN EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Pulilan.
            elif emergency_choice == "17":

                municipality = "Pulilan"
                rescue = "044-676-1126"
                police = "044-769-1204"
                fire = "044-676-7996"
                additional = "Provincial directory contact numbers"

            # ------------------------------------------
            # 3.18 SAN ILDEFONSO EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for San Ildefonso.
            elif emergency_choice == "18":

                municipality = "San Ildefonso"
                rescue = "044-677-0548"
                police = "044-677-1928"
                fire = "044-677-1790"
                additional = "Provincial directory contact numbers"

            # ------------------------------------------
            # 3.19 SAN MIGUEL EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for San Miguel.
            elif emergency_choice == "19":

                municipality = "San Miguel"
                rescue = "0917-715-2016"
                police = "0956-612-4410 / 0998-598-5398"
                fire = "0917-122-1079 / 0968-853-7312"
                additional = "Municipal Health: 0920-926-1124"

            # ------------------------------------------
            # 3.20 SAN RAFAEL EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for San Rafael.
            elif emergency_choice == "20":

                municipality = "San Rafael"
                rescue = "044-902-0075"
                police = "044-902-0185"
                fire = "044-761-5562"
                additional = "Provincial directory contact numbers"

            # ------------------------------------------
            # 3.21 SANTA MARIA EMERGENCY CONTACTS
            # ------------------------------------------

            # Assigns the emergency contact numbers for Santa Maria.
            elif emergency_choice == "21":

                municipality = "Santa Maria"
                rescue = "044-641-4783 / 641-5186"
                police = "044-641-7998"
                fire = "044-641-7996"
                additional = "Provincial directory contact numbers"

            # ------------------------------------------
            # 3.22 BACK TO MAIN MENU
            # ------------------------------------------

            # Closes the emergency hotline menu and returns to the main menu.
            elif emergency_choice == "22":

                emergency_menu = False
                continue

            # Handles invalid municipality selections.
            else:

                print("\nInvalid choice! Please select from 1 to 22.")
                continue

            # ------------------------------------------
            # 3.23 DISPLAY EMERGENCY CONTACT DETAILS
            # ------------------------------------------

            # Displays the emergency contact information of the selected municipality.
            print("\n================================")
            print("       EMERGENCY CONTACTS")
            print("================================")
            print("Municipality:", municipality)
            print("--------------------------------")
            print("NATIONAL EMERGENCY HOTLINE: 911")
            print("--------------------------------")

            # Displays the municipal rescue or disaster risk reduction contact.
            print("MUNICIPAL RESCUE / MDRRMO:")
            print(rescue)

            # Displays the municipal police contact.
            print("\nMUNICIPAL POLICE / PNP:")
            print(police)

            # Displays the municipal fire station contact.
            print("\nMUNICIPAL FIRE STATION / BFP:")
            print(fire)

            # Displays the additional emergency contact.
            print("\nADDITIONAL CONTACT:")
            print(additional)
            print("================================")

            # ------------------------------------------
            # 3.24 EMERGENCY CONTACT NAVIGATION
            # ------------------------------------------

            # Provides options to return to the municipality list or main menu.
            print("\n1) Back to Municipality List")
            print("2) Back to Main Menu")

            back = input("\nChoose an Option: ")

            # Returns to the municipality list.
            if back == "1":

                continue

            # Returns to the main menu.
            elif back == "2":

                emergency_menu = False

            # Handles invalid navigation selections.
            else:

                print("\nInvalid choice! Returning to Municipality List.")

    # ==========================================
    # 4. EXIT PROGRAM
    # ==========================================

    # Executes when the user selects Exit from the main menu.
    elif choice == "4":

        # Displays the closing message.
        print("\nThank you for using LigtasBayan!")
        print("Exiting system...")

        # Stops the main program loop.
        running = False

    # ==========================================
    # INVALID MAIN MENU SELECTION
    # ==========================================

    # Executes when the user enters an option that is not from 1 to 4.
    else:

        print("\nInvalid choice! Please select from 1 to 4.")