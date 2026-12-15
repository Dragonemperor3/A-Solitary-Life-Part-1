#thanks to Nyxondria on Discord for helping me set up the mod
default activities = []
default sunburn = False
label wake_up:
    c "They found out about the authorities' instructions to Reza."
    c "I had to explain to them that I had nothing to do with him."
    Nm sad "I understand what you mean, [player_name]. Some people just don't care about facts, only instinct."
    Nm normal "If it makes you feel better, I have your back. I won't let anyone harass you."
    c "Thanks, Naomi."
    c "We should probably get some sleep. It's almost 11 P.M."
    Nm "Yeah, we should."
    Nm smile "Are we still sleeping together?"
    $ activities = []
    menu:
        "Yes":
            c "Of course. You know I could never deny you that."
            Nm "Thanks, [player_name]. That means a lot to me."
            $ activities.append("night 1 sleep")
            scene eckannabedroom2 with fade
            m "Together, we went to the bedroom, and I got undressed."
            m "To my pleasant surprise, Naomi didn't say anything when seeing me naked this time."
            m "Although, this might be because we were both too exhausted to care and fell asleep almost immediately."
            play sound "fx/bed.ogg"
            c "Good night, Naomi."
            show naomi sleep with dissolve
            Nm "Good night, [player_name]."
            hide naomi with dissolve
            $ renpy.pause(2.5)
            scene eckannabedroom4 with fade
            $ renpy.pause(0.5)
        "No":
            c "Sorry Naomi, I'm too exhasted to do anything tonight."
            Nm sad "I understand. You had a long day."
            c "I'll sleep on the couch instead. You can take my bed."
            Nm confused "Are you sure? I don't mind sleeping on the floor as long as you get your bed."
            c "I'm positive."
            Nm normal "Alright, if you say so. Good night, [player_name]."
            c "Good night, Naomi."
            $ renpy.pause(1.5)
            scene o2 with fade #apartment at night
            m "I went to the living room and got undressed."
            play sound "fx/switch.wav"
            $ renpy.pause(0.2)
            scene o3
            m "Part of me was glad Naomi wasn't here to make fun of me or my body's \"vulnerability,\" as she called it."
            m "And yet, despite the long day, it took hours to find a comfortable position."
            $ renpy.pause(0.5)
            scene black with fade
            $ renpy.pause(2.3)
            #hide naomi with easeoutright
            scene o with fade
    play music "mx/chronos.ogg"
    $ save_name = "Chapter 6 - Naomi"
    $ _game_menu_screen = "navigation" #allows the player to open the menu again
    m "I realize that I overslept. Or so I thought."
    c "Oh shit, I'm late!"
    c "..."
    c "Oh right, I'm no longer ambassador."
    if "night 1 sleep" in activities:
        m "I noticed Naomi wasn't here."
        c "She's probably at the station."
    c "Still, I should probably get some breakfast."
    scene eckkitchenx3 with fade
    show naomi blank flip at right with dissolve
    m "Naomi got up before I did, and was already raiding the fridge."
    show naomi normal at right with dissolve
    Nm "Ah, Good morning [player_name]! Did you sleep well?"
    if "night 1 sleep" in activities:
        c "I slept like a baby. For a little bit I thought I overslept."
        c "Until I realized I'm no longer ambassador."
        c "Speaking of which, aren't you supposed to be at the station?"
        Nm smile "Bryce told me to take a day off. He said I work too much, but that also means I can spend more time with you!"
    else:
        c "Not that well. The couch wasn't very comfortable."
        Nm sad "I'm sorry to hear that."
        c "Don't be. I chose to do so."
        Nm normal "Maybe some coffee will help."
        m "Naomi had already turned on the coffee machine and made us both cups."
        c "Thanks, Naomi!"
        Nm smile "It's no problem!"
        Nm normal "By the way, Bryce told me to take today off, so we have the whole day to ourselves."
    $ anna_cured = persistent.eckannacured or persistent.annagoodending == True #update: no longer requires not-so-tragic-hero
    Nm normal "What do you think we should do?"
    c "I just got up, give me some time."
    Nm "Sorry, I just wandered if you had any ideas."
    Nm blank "Hmm..."
    Nm normal "I heard it's going to be hot today. How about the beach?"
    $ danger_reminded = False
    $ asked_once = False
    nvl clear
label naomi_question:
    $ sunburn = False
    menu:
        "Sure.":
            c "Sure, it sounds like the perfect day."
            Nm normal "Great, then let's get going soon."
            jump beach
        "No thanks." if not asked_once:
            c "I'm still a little tired from last night."
            Nm smile "We don't have to do anything you don't want to do."
            $ asked_once = True
            Nm "And I'll be with you the whole time."
            jump naomi_question
        "Still no." if asked_once:
            Nm sad "I didn't want to spend today wasting at home."
            Nm "But if it's what you want, I guess we're doing it."
            hide naomi with dissolve
            window show
            n "We ended up watching TV and playing various board games together instead."
            n "Halfway through, I wondered if I really should've taken on her offer."
            n "It's too late to change anything now."
            window hide
            nvl clear
            jump end_of_day_1
        "Didn't we almost die last time?" if not danger_reminded:
            Nm smile "Dont worry, we're not going back to that facility. Just a normal swim day today."
            $ danger_reminded = True
            jump naomi_question
    jump ml_main_menu
# shift + R to reload the game for testing, no need to exit everytime
label beach:
    scene black with fade
    $ renpy.pause(1)
    scene beach with fade
    play music "mx/tranquility.ogg"
    $ activities.append("beach")
    #to the surprise of absolutely nobody party crashers reference
    show naomi normal with dissolve
    m "We were not the only ones there. There were probably hundreds of other dragons who had the same idea."
    m "I even recognized some of them, like the rest of the police force, who appeared to be celebrating something, but they were too far away to make out what."
    menu:
        "Stay with Naomi":
            jump naomi_beach
        "Meet the gang":
            m "I ran towards Bryce, Sebastian, and Maverick. Naomi followed me, unsure of where I was going."
            m "Until we were close enough to meet them."
            show naomi normal at right with dissolve
            show maverick normal at right with dissolve:
                xalign 1.3 #there's probably a better way of doing this, but whatever, if it works it works
            show bryce normal flip at left with dissolve
            show sebastian normal flip normal with dissolve:
                center
                xalign -0.1
            Br laugh flip "Oh look who it is!"
            Br laugh flip "Naomi's human boyfriend."
            Nm stern "Bryce!"
            Br normal flip "I'm just teasing."
            Br "So you two are oficially in a relationship now?"
            Nm shy "Uh, no? We're just friends."
            Br flip laugh "Sure you are."
            Sb smile flip "You two are so cute together!"
            c "Is it that obvious?"
            Mv "Everyone is talking about you, [player_name]. And that includes your aquatic partner."
            Sb "You're a hero, [player_name]! You saved our entire civilization!"
            c "It's nothing, guys."
            Mv nice "No, it's everything. I thought you were with Reza, but I was wrong."
            Br "Speaking of, we're having a party for in your honor for you stopping him. Wanna join us?"
            $ activities.append("met police")
            menu:
                "Yes":
                    $ activities.append("joined party")
                    c "Sure, as long as Naomi is OK with it."
                    Nm smile "Of course."
                    Nm "On top of that, I couldn't make it to Bryce's barbecue, so I could at least attend this."
                    c "Are you doing anything specific?"
                    Br smirk flip "We weren't but now that you're here we could do some beach games."
                    c "Like what?"
                    Sb "Like volleyball."
                    Nm confused "But there are five of us here, how can we all play?"
                    if asked_once:
                        c "Don't worry, I can sit this one out."
                        Nm "Are you sure?"
                        c "Yeah, I'd like to take it slowly after what happened last night."
                        Nm normal "You did say you're still tired."
                        Nm sad "But I also don't want to leave you alone."
                        c "It's fine. Now that I'm not going anywhere we can hang out whenever we want."
                        Nm normal "You're right. There's nothing to worry about."
                    else:
                        c "I dont mind just watching."
                        Nm "Are you sure?"
                        c "I'm positive. Also, humans get sunburned easily, and I'd like to avoid that."
                        Br brow flip "Sunburned?"
                        c "If we stay outside too long without protection, our skin turns red, and it hurts to the touch."
                        Nm sad "Oh no! Why didn't you tell me?"
                        c "Because it was never needed until now."
                        Nm "Do we need to head home?"
                        c "As long as I stay in the shade I don't need to worry. Which is why I'd like to sit this one out."
                        Nm normal "Phew, you had me worried for a second."
                    hide maverick with dissolve
                    hide sebastian with dissolve
                    hide bryce with dissolve
                    hide naomi with dissolve
                    window show
                    n "And so the police force played volleyball with each other, with me watching the game from Sebastian's beach chair, under an umbrella."
                    n "Sebastian was by far the best at the game, beating everyone else every time. Even with team switching, he never lost a single round."
                    n "Some other dragons came up to me, but most respected my wish upon telling them that I'd like to relax."
                    n "Naomi dealt with the one that wasn't so understanding."
                    n "She also brought us sandwiches in between a game."
                    n "I decided to take a nap."
                    window hide
                    scene black with fade
                    stop music
                    $ renpy.pause(1.5)
                    scene beachx with fade
                    play music "mx/amb/night.ogg"
                    $ renpy.pause(1.5)
                    n "Before I knew it, it was already dark."
                    window hide
                    nvl clear
                    show naomi normal at right with dissolve
                    show maverick normal at right with dissolve:
                        xalign 1.3 
                    show bryce normal flip at left with dissolve
                    show sebastian smile flip normal with dissolve:
                        center
                        xalign -0.1
                    Sb "Looks like I win again!"
                    Br "How'd you get so good at the game?"
                    Sb "It's a secret."
                    Br smirk flip "Cmoooon tell me!"
                    Sb drop flip "Ok fine."
                    Sb "Years and years of practice."
                    Sb "(Also because I'm a runner and I can move faster than everyone else)"
                    Br stern flip "What was that?"
                    Sb "Nothing, chief!"
                    c "Hey, I've been meaning to ask. If all the police are here, who's watching the town?"
                    Br normal flip "Nobody. With Reza gone the town has gone back to being quiet."
                    Br smirk flip "And we brought a portable phone just in case someone did have to call."
                    Nm "We should probably get going. It's quite late."
                    Br normal flip "That would be a good idea."
                    Br "I had a lot of fun, but all good things must come to an end. Everyone must come to work tomorrow."
                    Nm sad "Aww, I wanted to stay with [player_name]..."
                    Mv nice "We could use someone else on the force. We might even be able to have you and Naomi work together."
                    Sb "Remember what happened last time, Mav?"
                    Mv normal "I was wrong, [player_name]. And I'm sorry for the way I treated you."
                    c "It's fine. Don't worry about it."
                    c "As for your offer, I'll think about it."
                    Nm smile "That means even more time with my special someone."
                    show maverick laugh with dissolve
                    Br laugh flip "Ha! Knew it!"
                    Nm shy "Did I say that out loud?"
                    show sebastian smile flip with dissolve
                    m "Sebastian can be heard trying not to laugh."
                    c "..."
                    Nm "We really should get going..."
                    Br flirty flip "Alright, have a good night you two lovefliers!"
                    jump end_of_day_1
                "No":
                    c "Sorry, but I promised Naomi I would be with her today."
                    Nm normal "Don't worry, we could do that on top of the beach."
                    c "I wanted this day to be between the two of us."
                    Nm smile "That's fine by me as well."
                    Br normal flip "Have fun you two!"
                    hide maverick with dissolve
                    hide sebastian with dissolve
                    hide bryce with dissolve
                    hide naomi with dissolve
                    $ sunburn = True
                    c "We gave Maverick, Bryce, and Sebastian their space and went back to our original spot."
                    show naomi normal at center with dissolve
                    jump naomi_beach
label naomi_beach:
    Nm "There's a lot of people here, aren't there?"
    c "Yeah. It feels like the whole town showed up."
    Nm confused "The whole town?"
    c "It was hyperbole."
    Nm normal "Ah, right."
    c "By the way, I'd rather not stay out in the sun too long, or else the radiation can cause sunburns."
    Nm concern "That's not good, but we have ointment."
    c "No, sunburns are a different thing. In extreme cases, we can get skin cancer."
    Nm sad "Oh."
    c "Don't worry, as long as I'm careful, It shouldn't be a problem."
    Nm normal "Phew. You had me worried."
    Nm smile "I'm going in the water, are you coming?"
    c "You sure love the water, don't you?"
    Nm "Maybe I do, maybe I don't."
    Nm "Are you coming?"
    menu:
        "Yes":
            c "Sure, I will join you."
            m "I hide behind a tree before taking my clothes off, hoping some of the other dragons don't see it."
            Nm smile "Aww, I forgot how cute you are under there!"
            m "And there it is."
            c "Naomi, this is embarassing enough already."
            Nm normal "Ok, ok, I'll stop."
            hide naomi with dissolve
            c "We both ran towards the ocean. The hot sand burned my feet, but Naomi picked me up and carried me to the water."
            scene eckwatersky01 with fade
            $ renpy.pause(0.5)
            play sound "fx/watersurface.ogg"
            $ renpy.pause(0.5)
            m "The water was colder than it seemed. I started shivering, but Naomi brough me closer for a hug."
            m "Once I stopped, she let go."
            show naomi normal with dissolve
            Nm "How's the water?"
            c "Colder than I thought."
            Nm "I don't blame you. Many dragons who have been dry will jump in and say the shock feels cold."
            Nm "You get used to it."
            c "But then why was the pool warm?"
            Nm smile "The pool was heated. The ocean isn't."
            c "I see."
            c "Didn't you say you wanted to explore the world?"
            Nm normal "I'm glad you remember. I have gone pretty far out, but I still saw no land."
            Nm "Sometimes I wonder if we're the only continent on the whole planet."
            Nm sad "That makes me feel small and irrelevant."
            c "You're not irrelevant, Naomi. I could not have stopped Reza without you. You've saved this entire planet!"
            Nm normal "That's one way to imagine it."
            c "No, really. You're just as much as a hero as I am."
            Nm smile "Aww, that's so sweet of you, [player_name]!"
            Nm normal "I'm getting hungry. How about some lunch?"
            c "Now that you mention it, I could eat something myself."
            Nm "Anything in particular you want?"
            c "Anything except fish."
            Nm "Perfect. I'll be back."
            c "Could I come back on the shore with you?"
            Nm "Sure. Grab on."
            hide naomi with dissolve
            m "Naomi was fast, and we were on shore quickly."
            $ renpy.pause(0.5)
            scene beach with dissolve
            $ renpy.pause(0.5)
            play sound "fx/flap1.ogg"
            m "Before I could say anything else, she was already gone."
            m "All I could do was wait."
            m "..."
            m "I decided I should probably put my clothes back on."
            m "I tried to wipe as much sand off as possible, but I couldn't get all of it off."
            m "As a result, it was a lot less comfortable than before I went to the beach."
            $ renpy.pause(1)
            play sound "fx/flap2.ogg"
            $ renpy.pause(2)
            show naomi normal with dissolve
            m "She came back surprisingly quickly, with a large bag."
            Nm "I brought us sandwiches from the café."
            Nm smile "Adine asked about you."
            c "What did she say?"
            Nm normal "Mainly what it's like being with you."
            Nm smile "I told her I'm happier than ever."
            Nm normal "And as usual I gave her a big tip." #if you think this is american defaultism, tipping cannonically exists in this game
            m "I look inside the bag. As she claimed, there are likely dozens of sandwiches, all wrapped."
            Nm "I don't know your exact taste, so I got one of everything."
            c "You didn't have to get so many for me."
            Nm smile "For {i}us{/i} [player_name]. This is for us." #italicizes
            c "Thank you, Naomi."
            Nm "I didn't forget about the drinks, either."
            m "I look into the bag again, and there are a few different drinks as well. Canned beer, soda, and bottled water, just to name a few."
            Nm "Bon appétit!"
            hide naomi with dissolve
            m "We both dug into our food."
            m "The sandwiches were small, so I ended up eating three of them."
            m "Naomi, being so much bigger and heavier, had eleven."
            c "Wow, Naomi, you must've been really hungry!"
            show naomi smile with dissolve
            Nm "I could say the same to you, [player_name]!"
            $ activities.append("swim")
            Nm smile "Are we ready to go back?"
            c "I've done enough swimming for one day."
            Nm normal "Fair enough."
        "No":
            c "I think I'll stay on the sand for now."
            Nm normal "Suit yourself."
            hide naomi with dissolve
            m "And she went off into the water by herself, to the suprise of absolutely nobody." #party crashers reference lol
            m "Apart from being the only living human on this world, I was also seen as a savior, almost a god."
            m "Several dragons came up to me, asking for autographs, just to talk, or even to take pictures."
            m "But then, one light blue, small dragon came up to me, whom I recognized."
            show lorem happy b with dissolve
            Lo b "I can't believe it! I'm actually seeing the famous [player_name] in person!"
            Lo normal b "Sorry, sorry, I'm just excited to see you!"
            c "I can tell."
            Lo happy b "So, I heard you're with Naomi now?"
            c "That's right."
            Lo "I'm so happy for you! No, really!"
            Lo relieved b "I wish I had a partner."
            c "Maybe one day. You don't have to rush."
            Lo normal b "Maybe you're right."
            show lorem normal b flip at left with move
            show ipsum normal at right with dissolve
            Ip happy "[player_name]? Is that really you?"
            c "The one and only."
            if lorem2unplayed: #MC will have not met ipsum yet
                Lo happy b flip "This is my roomate, Ipsum."
            else:
                Lo happy b flip "Oh, Ipsum's on the beach as well"
            Ip "Wow! I can hardly believe I'm seeing you in person!"
            Lo relieved b flip "Too bad I'm working today and can't stay here the whole day."
            Ip normal "He only came here to drop off a package, but he happened to see you."
            Lo "Speaking of which, I should probably head back before I fall behind."
            c "Good luck!"
            Lo normal b flip "Thanks. And good luck to you too!"
            hide lorem with dissolve
            play sound "fx/flap1.ogg"
            m "And then Naomi happens to appear right as Lorem leaves."
            show naomi normal flip at left with dissolve
            c "Oh, Naomi's back!"
            Ip "So do you want me to leave you two be?"
            c "Yes, please."
            Ip happy "Alright. Have fun!"
            hide ipsum with dissolve
            show naomi normal at center with move
            Nm confused "Who was that?"
            c "Just the delivery dragon's roomate. They both came up to see me."
            Nm normal "I see."
            Nm "Are you hungry? I could get us something."
            c "Yeah, I could go for something as well."
            Nm "I'll be back."
            play sound "fx/flap1.ogg"
            hide naomi with dissolve
            m "I decided to wait, and by wait, I mean spend more time talking to the dragons who came up to me."
            play sound "fx/flap2.ogg"
            $ renpy.pause(2)
            show naomi normal with dissolve
            Nm "I got us sandwiches from the café."
            c "Thanks, Naomi!"
            m "We were so starving that we totally demolished our sandwiches."
            Nm smile "So, you think you're ready to swim now?"
            c "I can't swim right after eating. I'd get cramps."
            Nm normal "Don't worry, I won't let you drown." 
            c "Still no, I just don't feel like it."
    c "But I don't mind playing in the sand."
    c "There's this human tradition of building castles with sand."
    Nm smile "Now I'm curious."
    c "There would even be contests to see who could build the biggest structures."
    Nm blank "That doesn't sound easy."
    c "It's easier than it looks. Here, let me show you."
    m "I dig my hands into the sand and form a pile. I then reshape the pile until it looks like a small castle."
    c "Now you try."
    Nm "Ok, so like this?"
    m "Naomi tries to recreate what I do, but all she can do is create a sand mound."
    Nm sad "I can't do it [player_name]. I'm just too clumsy."
    c "There's nothing to be ashamed of. You tried something new, and I'm proud of you!"
    Nm normal "That really does mean a lot. I thought I couldn't do simple tasks, and that I would end up like Remy."
    c "Please don't talk about Remy like that. He led me during this mission. He can do more than you think."
    Nm sad "You're right. That was mean of me."
    Nm "I heard he decided to volunteer at the orphanage. I should talk to him about this." #check for beach and not joined party, then have naomi mention apologizing later
    Nm cry "Actually, he seemed stressed last time I saw him. I really should check up on him."
    Nm "Now I feel even worse for what I said about him."
    c "Naomi..."
    Nm hurt "Yes, [player_name]?"
    c "You can and should talk to him next time you have free time."
    c "His health is more important than our relationship."
    Nm "I don't want to be here anymore. Let's just go home."
    jump end_of_day_1
label end_of_day_1:
    show o3 with fade
    stop music
    if "beach" in activities:
        play sound "fx/door/door_open.wav"
        $ i = 0
        while i < 5: #no support for for loops without a python block
            $ i += 1
            queue sound "fx/silence.ogg"
        queue sound "fx/door/door_close.ogg"
        m "We got home really late. Naomi's comment about Remy slowed her down a lot."
    if anna_cured:
        m "Looks like there is a message on the answering machine."
        play sound "fx/answeringmachine.ogg"
        $ renpy.pause(0.5)
        An "Hey [player_name]!"
        An "Thanks to your PDA, the doctors were able to cure my cancer."
        An "I heard you have a degree in biology, I could use a new lab assistant."
        An "If you're interested, come to the facility whenever you can."
        play sound "fx/answeringmachine.ogg"
        $ renpy.pause(0.5)
        m "No wonder Anna was in a good mood yesterday."
    scene eckkitchenx with fade
    $ renpy.pause(0.5)
    m "It was dinner time. I opened the fridge and prepared us what little food there was left."
    $ renpy.pause(0.5)
    if "beach" in activities and "joined party" not in activities:
        m "Naomi barely touched hers."
        c "What's wrong?"
        show naomi hurt with dissolve
        Nm "I can't stop thinking about what I said."
        c "About Remy?"
        Nm "Yes. I know he didn't hear me, but part of me feels like I personally insulted his family."
        Nm cry "Especially Amelia, his girlfriend before she died."
        Nm hurt "The loss affected him deeply."
        c "It's OK, Naomi."
        Nm "No it's not. I feel terrible for what I said."
        c "Naomi, he's more forgiving than you think. I met him myself."
        c "Remember when I told you that our dreams were actually altername timelines?"
        Nm hurt "Yeah. I remember."
        c "In one dream, I acted like a jerk to Remy, but he gave me another chance after I apologized to him."
        c "And he had only known me for a couple of days at that point. I think he'd love to be able to talk to you."
        Nm sad "Alright, I'll talk to him as soon as I can."
        c "I should probably shower. I have sand on my body that I need to wash off."
        Nm "I'm going to bed. Good night."
        hide naomi with dissolve
        m "It was unlike her to go to bed this early, but I do feel like she needs to relax a bit more and not overwork herself."
    else:
        window show
        n "It was a rather uneventful dinner."
        n "After eating, I told Naomi that I would take a shower."
        n "She went to bed early tonight. I can't say that's a bad thing."
        window hide
        nvl clear
    scene bath with fade
    play music "fx/shower.ogg" #this is technically a sound effect but i need it to loop
    m "I took off my clothes, turned on the water and adjusted it until it was the perfect temperature."
    if "beach" in activities:
        m "Wet sand was surprisingly tough to get off."
        m "Even if it did come off, more often than not the sand wouldn't go down the drain."
        if sunburn:
            m "Then, suddenly, I felt a sting on my neck when washing it."
            c "Ow ow ow!" with vpunch
            m "I lightly touch my neck, and it still hurts, but not as much."
            m "I decide to look in the mirror. I saw just what I feared."
            c "Shit, I'm sunburned!"
            m "Taking to Bryce's force must've taken more time than I thought. I dont remember being on the beach long enough to affect me."
            m "But I still need to shower..."
            menu:
                "Endure the pain":
                    m "I decided to just wash my neck anyway. I lowered the temperature and was very careful with the soap."
                    m "It still hurt like hell though. I should've been more careful at the beach."
                    $ activities.append("wash neck while burned")
                "Avoid neck":
                    m "I decided the pain wasn't worth it. I can always wash my neck outside of the shower if needed."
                    m "Hopefully ointment would at least help, even if it didn't cure it."
        $ renpy.pause(1)
    else:
        m "I just took a quick shower."
        m "Since I didn't do much today, I did not think I needed to be quite as thorough."
    play sound "fx/wheel.mp3" #shortened part of creak2.ogg
    stop music
    m "I turned off the shower, grabbed a towel, and dried off."
    m "Then, I went to bed with Naomi."
    scene eckannabedroom2 with fade
    if "night 1 sleep" in activities:
        m "I decided to sleep with her just like I did last night."
    else:
        m "This time, I decided to sleep with her. I didn't want to wake up with little sleep again."
        m "No, not like that, I literally just snuggled up to her."
    m "She was already asleep and didn't notice me crawling onto the bed."
    $ renpy.pause(2)
    scene eckannabedroom4 with fade
    m "She was already gone when I woke up."
    m "I remembered that she said she had work today."
    m "..."
    m "I should probably get my day started as well."
    $ shopped = False
    $ naomi_suggested = False
    jump choice
label choice:
    menu:
        "Join police" if "joined party" in activities or naomi_suggested:
            m "After breakfast, I went to the police station to speak to Bryce."
            $ job = "police"
            jump police_force
        "Talk to Anna" if anna_cured:
            m "After breakfast, I went to the production facility to become Anna's new assistant."
            $ job = "assistant"
            jump meet_anna
        "Grocery shopping" if not shopped:
            m "After breakfast, I went to the grocery store, realizing my fridge is empty."
            $ job = None
            $ shopped = True
            jump shopping
