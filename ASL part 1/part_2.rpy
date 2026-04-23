label police_force:
    scene office with fade
    play music "mx/prophecy.ogg" fadein 1.0
    m "Now where are they..."
    m "After searching for a while, I find Bryce."
    show bryce normal with dissolve
    Br "Hi [player_name]! What are you doing here?"
    c "Maverick told me you needed help."
    Br "He's right. After the Reza case, we realized just how understaffed we actually are."
    c "Naomi does seem to work a lot, doesn't she?"
    Br laugh "She does. I like her, but she doesn't know when to take a break."
    Br sad "This is not good for her in the long run."
    c "Maybe I could take some pressure off her."
    Br normal "That would do not just her, but the whole town some good."
    Br sad "Reza may be dead, but the panic around him isn't."
    c "What do you mean?"
    Br "People have been calling us constantly, asking for protection. They don't realize it was no longer needed."
    c "But didn't you have a phone at the beach? Why didn't it ring?"
    Br normal "Because Kalinth has been taking up the calls that day, and she would only contact us for more serious cases."
    c "So does that mean I can join the force."
    Br smirk "Absolutely. We'll show you what to do."
    Br "Follow me."
    scene hatchery with fade
    c "Why are we at the orphanage again? Were more eggs stolen?"
    show bryce sad with dissolve
    Br "Something was stolen, but it wasn't eggs."
    Br "One of the staff was robbed."
    c "So you'd like me to help investigate?"
    Br laugh "You're not ready for this."
    c "But you asked me for help on investigations before?"
    Br "I gave you the easy part. This is the real deal."
    #i want to do research for this part to make it decently accurate
    Br "You're going to work your way up. I'll walk you through this. You'll learn."
    c "Ok, Bryce."
    Br smirk "It's \"Chief\" now."
    c "Sorry, Chief."
    Br laugh "Don't worry, it's your first day."
    Br normal "Anyway, the first step is to make sure the area is secure and that no one is injured."
    Br "You can start off with checking if everyone is safe."
    Br "If not, there is a first aid kit in the hallway."
    c "No problem, Chief."
    Br "Good luck!"
    scene kolorphanagehall with fade #credit to Kolsavdur for this
    m "Upon walking in, I see a bunch of people still shocked at what happened. A couple of them I knew."
    image kolorphanagehall = "bg/orphanagehall_kol.png"
    show adine sad flip at left with dissolve
    show remy sad at right with dissolve
    show sebastian drop b at center with dissolve:
        xalign 1.2
    Ad "And then since I couldn't do anything, I had to give him my wallet."
    Ry "That's terrible!"
    Ry "Why would anyone want to rob you, Adine?"
    Sb "We think the Reza incident caused the thief to take an \"Every dragon for himself\" approach."
    Ry "But Reza is no longer a threat."
    Sb "Believe me, I don't understand it either."
    m "Just then, they noticed me."
    Ad normal flip "[player_name]! Thank goodness you're here!"
    Ad sad flip "Someone came here and robbed me. He had a disguise so I couldn't see who it was."
    c "Is everyone OK?"
    Ad annoyed flip "Do I look OK to you?"
    c "I meant physically OK. No injuries?"
    Ad disappoint flip "No injuries, but emotionally distressed."
    Sb normal b "Wait, how did you get that police badge?"
    c "I talked to Bryce earlier. He let me join the force."
    Sb smile b "It's good to have another helping hand. Welcome to the team [player_name]!"
    c "Bryce told me not to interfere too much, since I'm still new."
    Sb normal b "He's right. Start with the simple tasks, but watch us."
    Sb "I didn't start with what I'm doing now. I had to get experience as well."
    c "Remy, how are you doing? It's been a while."
    Ry smile "A bit better. I reconnected with Adine and started volunteering as well."
    Ry sad "Well, I WAS doing better until this happened."
    Br "[player_name], are you done?"
    c "Sorry Chief!"
    c "It looks like I can't continue talking. I gotta go."
    c "Don't worry. We'll find the culprit."
    Ad normal flip "Thank you [player_name]."
    Ry normal "It was nice seeing you again, [player_name]! Good luck!"
    hide adine with dissolve
    hide remy with dissolve
    hide sebastian with dissolve
    m "I continued checking every room until I found everyone. Thankfully, no one was injured."
    show hatchery with fade
    show bryce stern with dissolve
    Br "What happened? What took so long?"
    c "I talked to Remy and Adine."
    c "And Sebastian was already there."
    Br normal "I guess I should've told you that you need to learn to not waste time talking to people about personal matters. Time is everything."
    Br "Does anyone need medical attention?"
    c "Thankfully, no."
    Br smirk "That's great to hear!"
    Br normal "The next step is gathering evidence."
    scene black with fade
    window show
    n "We spent a lot of time on this."
    n "Bryce and Sebastian showed me how to look for anything out of the ordinary, as well as being careful when handling evidence."
    n "After a couple of hours, I had paperwork. A lot of paperwork."
    n "I had to write reports on the crime scene and information that was gathered."
    n "This took the rest of the shift."
    window hide
    nvl clear
    $ renpy.pause(1)
    jump end_of_day_2
label meet_anna:
    play music "mx/spearhead.mp3" fadein 1.0
    scene gate with fade
    m "Anna told me to meet inside the facility."
    scene fac12 with fade
    $ renpy.pause(1)
    scene facin with fade
    c "Where is she?"
    $ renpy.pause(1)
    c "This must be her office."
    play sound "fx/knocking1.ogg"
    $ renpy.pause(1.9)
    play sound "fx/door/door_open.wav"
    $ renpy.pause(0.1)
    show anna smirk b with dissolve
    if annastatus == "dead" or annadead == True: #a failsafe, should never activate
        s "Something went wrong."
        jump ml_main_menu
    An "Ah, the little human."
    An "Come in."
    scene testingroom with fade
    show anna smirk b with dissolve
    c "I heard your message."
    An "Yeah, and with the bastard Damion gone, I could use a new assistant."
    An face "One who won't try to blackmail me."
    c "Wait, he did that?"
    An disgust b "Yeah. And when the police raided his house, they found evidence against me."
    An face "Now I can only work under certain limitations."
    m "No wonder she didn't like him."
    c "So, what are you doing now?"
    An disgust b "They assigned me to look through the PDAs and copy the most important data. Such as the same cure they used on me."
    c "I'm surprised they let you have the PDA if they don't trust you."
    An face b "That's the thing. They modified the PDA so they can track everything I do with it."
    An sad b "They're not taking chances anymore. I'm surprised the council didn't throw me in jail."
    An normal b "But enough about that. I'm cured, and you're here."
    An "The council wants me to figure out how to mass produce the cure."
    An smirk b "Said they had to spend more resources to build one for me."
    An "They know I'm too useful to let die."
    c "I'm sure you can use your skills elsewhere."
    An normal b "I already plan to."
    if sunburn:
        An sad b "Wait, what's that on your neck? You're redder than everywhere else on you."
        c "I got sunburned."
        An "Hold on, I have ointment."
        m "Anna grabbed a tube from one of the cabinets, squeezed it, and put some of the cream on my neck."
        m "It still stung."
        c "Thanks, Anna."
        An normal b "Hey, you saved my life. I owe you at least this."
    An "Anyway, the cure they made for me involved using gold to make a new bacteria to attack the cancer."
    An "They want me to find a cheaper, faster way of producing said bacteria."
    An sad b "Just like with the cancer, not much progress has been made."
    c "Can't we artificially create gold? We could do that back home before the solar flare."
    An face b "I'm a biologist, [player_name], not a nuclear physicist."
    An "And even if I knew how, we don't have the technology for it. Like, what the hell is a \"particle accelerator?\""
    c "It accelerates particles."
    An "It was a rhetorical question. I read the entry on it."
    An "We just don't have the ability to build one, let alone enough to keep up with demand."
    c "Well, with me around, that could change."
    An normal b "That would be nice. Then I could get back to doing science on my terms."
    c "Speaking of nuclear physics, we also figured out how to fuse hydrogen into helium. We could have a new energy source."
    An smirk b "I heard humans were vulnerable, but damn, is their technology impressive."
    c "W-where did you hear that?"
    An "Your girlfriend mentioned it to the other officers, and word spreads fast around here."
    c "Well I can assure you we are not to be underestimated. Everyone says I'm kind, but I'm not harmless."
    An "I know, and this makes your heroic actions even more impressive."
    An normal b "Most of us would not have the courage to stand up to Reza, out of fear of being shot."
    c "It was the right thing to do."
    An "Either way, you saved us, and I'll forever be grateful."
    An smirk b "Especially your cancer cure."
    An normal b "I still have a few other ideas we could try."
    hide anna with dissolve
    window show
    n "We spent all day trying various things to produce the bacteria we needed."
    n "Nothing worked."
    n "The reality of being a scientist hit me today; things rarely work on the first try."
    n "But at least Anna seemed nicer to be around than usual."
    window hide
    nvl clear
    jump end_of_day_2
label shopping:
    play music "mx/zhong.ogg" fadein 1.0
    scene store with fade
    m "Well, here I am. At the store."
    m "I still have some money left from what the council gave me."
    show zhong normal c with dissolve
    St "Welcome!"
    St "Oh, it's you! The human who saved us!"
    c "Thank you! And yes, I hear it all the time."
    St "It's true. We would've been wiped out had it not been for you."
    St "Anyway, how can I help you?"
    c "I'm just looking around for now. I never got to actually shop here before."
    St "Ah, carry on, then. Let me know if you need any help."
    c "Will do!"
    hide zhong with dissolve
    m "Let's see..."
    $ items = []
    $ browsed_health = False
    jump store
label store:
    menu:
        "Browse the bread selection" if "bread" not in items:
            m "The bread selection is surprisingly big. I didn't expect dragons to be so big on bread."
            m "I don't know what to get."
            m "..."
            m "You know what? Whole wheat seems good."
            m "Gotta go with what I'm familiar with."
            $ items.append("bread")
            jump store
        "Browse the produce section" if "produce" not in items:
            m "There's a lot of produce. I guess not every dragon here is a carnivore."
            m "Many of these I don't even recognize. For example, this \"Parapple\" looks like nothing I know back home." #i just made the name up on the fly ok?
            m "Oh, here's stuff I do recognize. Tomatos, lettuce, bananas, grapes..."
            m "I'll be more careful this time than to let it expire."
            m "Oh, and I found eggs too. That makes breakfast easier."
            $ items.append("produce")
            jump store
        "Browse the meat section" if "meat" not in items:
            m "This is not very surprising. All kinds of meat."
            m "Fresh, smoked, dried, and pre-packed meat, burgers, nuggets, hot dogs and sausages, et cetera..."
            m "They have it all."
            m "I better stock up on this."
            $ items.append("meat")
            jump store
        "Browse the health section" if browsed_health == False:
            m "They have quite a lot here."
            m "Vitamins, skin care, supplements, and even birth control."
            if sunburn:
                m "Wait, I said they have skin care, didn't I? They might have something for my sunburn."
                m "..."
                m "Sure enough, \"Aloe vera.\" I will definitely need this."
                $ items.append("aloe")
            else:
                m "I don't need anything now, but that would be good to know for the future."
                m "I think in a previous timeline that pink dragon came here."
                m "Her name was... Vara, I think?"
            $ browsed_health = True
            jump store
        "Checkout" if len(items) >= 2 + int("aloe" in items):
            if len(items) == 2 + int("aloe" in items):
                m "I feel like I don't have everything. Checkout anyway?"
                menu:
                    "Yes":
                        pass
                    "No":
                        jump store
            show zhong normal c at right with dissolve
            St "You ready?"
            c "Yeah, I'm ready."
            St "Great, just let me scan everything."
            m "The store clerk scanned all my items, one by one."
            m "He also presses a few buttons on the screen."
            St "..."
            $ cost = int("meat" in items) * 45 #true becomes 1, false becomes 0
            $ cost += int("bread" in items) * 22 
            $ cost += int("produce" in items) * 16
            $ cost += int("aloe" in items) * 5
            St "Your total is [cost] scales."
            m "I hand him the money, and he bags the items for me."
            St "Thank you, have a good day!"
            c "Thank you!"
            m "I return the shopping cart and take the bags with me, back to my apartment."
            jump end_of_day_2
label end_of_day_2:
    if "morning cafe" in activities:
        jump end_of_day_3
    stop music fadeout 1.0
    scene o3 with fade
    play sound "fx/door/door_open.wav"
    $ i = 0
    while i < 5:
        $ i += 1
        queue sound "fx/silence.ogg"
    queue sound "fx/door/door_close.ogg"
    $ renpy.pause(1)
    window show
    if job == "police":
        n "I got to see Naomi at work briefly, but then I had to get my own office, as being next to her was distracting everyone else."
    else:
        n "I didn't see Naomi at all today."
        n "I wondered where she was, but then I remembered that she probably just stayed after her shift like she usually does."
    scene eckkitchenx with fade
    if shopped:
        n "Thankfully, since I went grocery shopping today, there was plenty of food for a while."
        n "I did, however, have to throw out the one moldy food that was in there."
        if "aloe" in items:
            n "I also applied the aloe to my neck, hoping it would be better the next day."
    else:
        n "I opened the fridge, and there was literally only a single thing in there. I MUST buy groceries tomorrow."
        n "And the worst part? That food was moldy, so I went to bed with no dinner."
        n "Is this how Naomi feels after skipping her lunch break?"
    window hide
    nvl clear
    scene eckannabedroom2 with fade
    c "Well, another day gone by."
    c "I'm starting to get used to life here."
    $ renpy.pause(3)
    scene eckannabedroom4 with fade
    play music "mx/morningrise.ogg"
    c "Another morning."
    c "Time for breakfast."
    scene eckkitchenx3 with fade
    m "I open the fridge."
    if shopped:
        if "produce" in items:
            c "I'm craving eggs."
            play sound "fx/egg.ogg"
            queue sound "fx/egg.ogg"
            queue sound "fx/egg.ogg"
            m "I took out a few eggs from the fridge and cracked them over the stove."
            play sound "fx/fry.ogg"
        else: #you cannot get here without bead or meat either (without cheating) so no need to check for those
            m "I was craving eggs, but I forgot to buy them."
            c "Oh well, I could make a sandwich."
        c "Now I should probably start looking for a job."
        $ naomi_suggested = True
        m "Upon checking my mailbox after breakfast, there was a letter from Naomi that caught my interest."
        stop sound
        window show
        n "Dear [player_name],"
        n "I'm sorry we couldn't hang out more."
        n "I have been quite busy with the case of a robbery at the orphanage."
        n "I'd like to meet at the café again. Just you and me."
        n "Also, Bryce is interested in adding you to the team. If you're interested, feel free to come by the station when you can."
        n "I hope to see you again soon."
        n "Sincerly, Naomi"
        window hide
        nvl clear
        if "joined party" in activities:
            c "I already knew about Bryce's offer."
        c "Maybe I will join."
        c "Too bad I already ate. I would've loved to go to the café with her."
        c "Oh well, maybe I'll get something light there."
        jump morning_cafe
    else:
        c "Oh, right. No food."
        c "It looks like I'm going out for breakfast."
        c "I cant sustain this, so I'll have to shop today."
        jump morning_cafe
label morning_cafe:
    $ activities.append("morning cafe")
    stop music
    scene cafe with fade
    play music "mx/shoal.ogg"
    m "Naomi said she'd be here, but I don't see her."
    m "Oh wait, there she is."
    show naomi normal with dissolve
    Nm "Oh, hello [player_name]!"
    Nm "I'm guessing you saw my letter?"
    if shopped:
        c "I did. I already had breakfast, though."
        Nm smile "That's fine. I'm just happy to see you again!"
        c "I'm happy to see you too, Naomi."
        m "Just then, our waitress came."
        show naomi normal at right with move
        show adine normal flip at left with easeinleft
        Ad "Welcome back!"
        m "Adine was smiling, but deep down she looked worried. Probably because of the robbery the letter mentioned."
    else:
        c "I didn't, actually. I was too hungry to check the mail."
        Nm confused "Too hungry? Did something happen?"
        c "Yeah, I missed dinner last night."
        Nm sad "I'm sorry you had to go through that."
        c "But I'm here now."
        Nm normal "True."
        Nm sad "To tell you the truth, I missed my lunch break yesterday. Again."
        Nm "I know I should take better care of myself, but I can't leave behind Adine."
        if job == "police":
            c "I heard she got robbed?"
            Nm "Yeah, at claw point, apparently."
            c "We'll find the culprit together, won't we?"
            Nm normal "Yeah, we will. If we can stop Reza together, we can do anything!"
            c "Speaking of Adine, here she comes."
            show naomi normal at right with move
            show adine normal flip at left with easeinleft
            m "Adine was smiling, but it was clear that she was secretly worried."
        else:
            c "What happened to Adine?"
            Nm "She got robbed at claw point."
            c "That's awful!"
            Nm "I know, and she had to hand over her wallet."
            Nm "We're trying to find out who did it, but the Reza case left everyone stressed out."
            c "Speaking of Adine, here she comes."
            show naomi normal at right with move
            show adine normal flip at left with easeinleft
            m "Adine was smiling, but she seemed worried. Likely because of the robbery."
    Nm "I know what you're thinking, Adine, and don't worry, we will get you your wallet back."
    Ad giggle flip "Thanks, I'm struggling enough as is."
    Ad normal flip "What can I get you two?"
    Nm "I'll have the fish with a side of algae."
    Ad "And for the human?"
    if shopped:
        c "I'm good for now, thanks."
    else:
        c "I'll take the scrambled eggs, please."
    Ad "Any drinks?"
    Nm "Just water for now."
    c "Coffee for me."
    Ad "Coming right up!"
    show adine normal at left #unflips
    hide adine with easeoutleft
    show naomi normal at center with move
    Nm "Anything you did yesterday? I bet you had fun without me."
    if job == "police":
        c "You saw me in the office, didn't you?"
        Nm shy "Oh yeah. I was too hungry to remember I saw you. Like I said, I missed my lunch break again."
        Nm sad "I'm really sorry about that."
        c "I'm worried about you, Naomi. You need to take better care of yourself."
        Nm sad "I know, I know."
        c "With me on the force, maybe there'll be less paperwork for you."
        Nm normal "That would be nice."
    elif job == "assistant": #first elif in this entire mod lol
        c "I became Anna's new assistant."
        Nm stern "Oh, Anna."
        c "She's actually been fairly nice. At least to me."
        c "Though it might be because my PDA had the cure to her cancer."
        Nm normal "That explains her mood the other day."
        Nm smile "And hey, after all you did for us, you deserve to be treated well."
    else:
        c "I went to the store and bought groceries."
        Nm "Oh?"
        c "Yeah, my fridge was completely empty."
        Nm blank "Yeah, I remember it being pretty low last time I was in your apartment."
        c "I should be stocked up for a while."
        Nm normal "Hopefully."
    if "beach" in activities and "joined party" not in activities:
        Nm normal "By the way, I did talk to Remy like you said."
        Nm smile "You were right. He's actually really sweet."
        Nm "He gave me a hug and told me it was OK."
        c "Aww."
        Nm "I feel a lot better now."
    m "Just then, Adine came back with our food."
    show naomi normal at right with move
    show adine normal flip at left with easeinleft
    Nm "Thanks!"
    c "Thank you!"
    Ad giggle flip "You're welcome!"
    show adine giggle with dissolve
    hide adine with easeoutleft
    show naomi normal at center with move
    c "Can I talk to you? Something has been haunting me."
    Nm smile "You know you always can."
    c "Thank you."
    c "It's about humanity."
    Nm normal "What about humanity?"
    c "Remember when I said I lost contact with them?"
    Nm concern "I don't like where this is going."
    c "Yeah, that's the problem."
    c "I get to live here in luxury, while the rest of humanity is struggling to survive."
    Nm sad "Oh right, that's why you came here in the first place."
    c "I've tried to ignore the thought for the past few days, but it keeps coming up."
    Nm normal "You can always vent to me. I don't mind."
    Nm "And humanity losing contact wasn't your fault."
    Nm stern "Reza was the one to blame."
    Nm "You actually cared about humanity, while Reza just wanted to save his own butt."
    Nm normal "And based on what you told me about time travel, humanity might be safe in another timeline."
    c "I feel a little better now. Thanks Naomi."
    c "But another thing: While Reza may have got what was coming, I can't say the same for the ones who set him up."
    Nm sad "Oh yeah, the leaders back home set him up."
    c "Yeah, and they won't be seeing justice. Instead, it's the civilians being punished for Reza's actions."
    Nm "No one deserves to be punished for the sins of someone else."
    Nm "I always forget how bad it is back home."
    Nm normal "But hopefully they'll get caught, right?"
    c "Even if they did, nothing will happen. They have near absolute power."
    Nm sad "Oh."
    c "I hope I didn't dump too much on you."
    Nm normal "No, it's OK. It's not healthy to bottle up your emotions."
    c "Thanks, Naomi. I feel {i}a lot{/i} better now."
    if shopped:
        Nm "My food is getting cold, so if you don't mind, I should start eating."
        c "Good idea."
        m "I let Naomi finish her fish while it was still warm enough to eat."
        m "She finished pretty quickly."
    else:
        Nm "Our food is getting cold, so I think we should start eating."
        c "Good idea."
        m "We both minimized talking and started eating while our food was still warm."
        m "She finished quickly, but I took longer."
    show naomi normal at right with move
    show adine normal flip at left with easeinleft
    Ad "Are you done?"
    Nm "Yeah, I think we're ready."
    Ad "Alright."
    m "She took our plates and cups and handed us the bill."
    show adine normal at left
    hide adine with easeoutleft
    show naomi normal at center with move
    Nm "I don't mind covering it."
    c "Are you sure?"
    if shopped:
        Nm "I'm sure. And didn't you say you needed to find work?"
        c "I did."
        c "But you've spent so much for me already, I feel like I'm not contributing."
        Nm smile "Don't worry about financial support, I can afford it."
        Nm "Just being there when I need it the most is enough."
        Nm normal "But I do agree that you should get a job."
    else:
        Nm "I'm sure. And didn't you say you needed to shop?"
        c "I did."
        c "But you've spent so much for me already, I feel like I'm not contributing."
        Nm smile "Don't worry about financial support, I can afford it."
        Nm "Just being there when I need it the most is enough."
        Nm normal "But you shouldn't keep skipping meals. You should get groceries."
    c "Can I cover the tip at least?"
    Nm "If you don't mind, sure."
    m "I left some cash for Adine, and Naomi paid the bill."
    Nm "By the way, I'd like to meet again tonight. Will you be in your apartment?"
    $ player_apt = True
    menu:
        "Sure we could do that.":
            c "Sure. we could meet up again. Just don't stay too long after your shift."
            Nm smile "Don't worry, I'll take better care of myself."
        "Actually, can we hang out in yours?":
            $ player_apt = False
            c "Your apartment is so much nicer. Can we meet in yours?"
            Nm confused "Really? I thought it was a just OK."
            c "No, really. I enjoyed my time there."
            Nm "Well sure, We can meet there after work."
    Nm normal "Speaking of which, my shift starts soon."
    c "Good luck!"
    Nm "Thanks! I'll see you tonight!"
    hide naomi with easeoutleft
    if not shopped:
        m "I should definitely go buy groceries."
        jump shopping
    else:
        m "I should definitely look for a job."
        jump choice
label end_of_day_3:
    stop music fadeout 1.0
    if not shopped: #MC did go shopping by day 3, so this is basically a "shopped first" variable now
        m "After putting away everything, I realized I'm a little late for work, but I think it won't be too bad."
        if job == "assistant":
            m "Anna was a little annoyed at me being late, but it could've been worse."
            m "I was tempted to remind her of her past, but I decided against it."
        else:
            m "Bryce let me off with a reminder to show up to work on time."
            m "I told him I wouldn't be late again."

    else:
        m "Well, an interesting first day at work."
    m "..."
    if player_apt:
        m "Naomi was supposed to meet me in my apartment tonight."
        jump player_meeting
    else:
        m "I was supposed to meet in Naomi's apartment tonight."
        jump naomi_meeting
label player_meeting:
    play music "mx/cruising.ogg"
    scene o with fade
    m "It was just past 5. I was about to sit down and read when I heard the doorbell ring."
    play sound "fx/door/doorbell.wav"
    $ renpy.pause(2)
    c "I'm coming!"
    play sound "fx/door/door_open.wav"
    $ renpy.pause(1)
    show naomi normal with dissolve
    $ activities.append("player apartment")
    Nm "There you are!"
    c "Isn't it a little early for you?"
    if job == "police":
        Nm "Thanks to having you in the force, we could finish the paperwork much faster."
    else:
        Nm normal "There was the robbery, but not much else. It was unusually quiet."
        if shopped:
            c "Robbery?"
            Nm "A robbery at the orphanage."
            c "I see."
    c "I'm sorry my apartment is barren compared to yours."
    Nm smile "I agreed to this, remember?"
    c "Oh yeah, you did say that."
    Nm "I'm sure we'll find something to do."
    c "Well I know you're not a reader, but I have a lot of books."
    Nm normal "That is true. I could never get into reading."
    c "..."
    c "Wanna just go to the park?"
    Nm "Sure."
    stop music fadeout 1.0
    scene black with fade
    play music "mx/serene.ogg" fadein 1.0
    scene town2 with fade
    m "Well, here I am. Back at Tatsu Park."
    Nm "Wow, I forgot how pretty this place is."
    c "But don't you see it every day?"
    show naomi normal with dissolve
    Nm "Ever since I joined the police force, I have been too busy for outdoor activities."
    Nm "This is my first time here in years."
    c "Now that you mention it, I've never been here long enough to really appreciate the natural beauty."
    c "Now that I'm not in a rush to help with investigations, I could actually relax."
    Nm "I know. Since I'm not overworking, I can really sit down and hear the trees rustle in the wind."
    Nm sleep "It's quite peaceful here."
    c "It really is, isn't it?"
    Nm smile "Let's check out Tatsu Avenue. It's even better."
    scene park2 with fade
    m "Wow. I thought cherry blossoms were exclusive to Japan, but here they are 65 million years in the past."
    m "Or, maybe they're not cherry blossoms, but some other species of pink tree."
    c "{cps=3}Wow.{/cps}"
    c "Some of the ones in the distance look like cotton candy."
    show naomi normal with dissolve
    Nm "They kind of do."
    Nm shy "Oh, am I blocking the view?"
    menu:
        "Yes":
            Nm "Oh, sorry."
            show naomi shy at right with move
            Nm "Better?"
            c "Much better."
            Nm normal "Alright."
        "No":
            Nm normal "Alright."
    c "Still, they aren't nearly as pretty as you are."
    Nm smile "You mean it?"
    c "You know I would never lie to you."
    Nm "I know you wouldn't."
    Nm normal "So, what are you going to do now?"
    c "I might just stay here for the rest of the day."
    Nm blank "I meant in the long term. Now that you're not going back, what are your goals?"
    c "My goals?"
    menu:
        "To live a quiet, peaceful life.":
            $ goal = "live a quiet life"
            Nm normal "I don't blame you, after what you've been through."
        "To benefit society.":
            $ goal = "improve society"
            Nm normal "A selfless goal, indeed."
        "To protect our people and environment.":
            $ goal = "protect people"
            Nm normal "Just like I'm doing right now."
        "I don't know yet.":
            $ goal = None
            Nm normal "Take your time. I'll still support you regardless."
    c "But what about you? What are your goals?"
    Nm "It was originally to explore the world."
    Nm smile "But now it's to be with you."
    c "That's so sweet of you to say that."
    c "But I think I'd like to relax for a few minutes."
    Nm "I think I will join you."
    image park_night = "bg/park4.png"
    stop music fadeout 1.0
    scene black with dissolve
    $ renpy.pause(3)
    scene park_night with fade
    play music "mx/amb/night.ogg"
    m "\"A few minutes\", eh [player_name]?"
    show naomi sleep with dissolve
    c "Naomi is still asleep."
    m "I gently wake her up."
    Nm surprised "No, Bryce, I'm not falling behind!"
    Nm normal "Oh, it's just you."
    Nm shy "Was I really out that long?"
    c "You and me both."
    c "Let's get going."
    Nm "Agreed."
    scene np4 with fade
    c "By the way, what were you dreaming about?"
    show naomi confused with dissolve
    Nm "What do you mean?"
    c "When I woke you up, you said something about falling behind."
    Nm shy "Uh, forget that."
    c "Now you've made me even more curious."
    Nm "No, it's not important."
    c "Cmon!"
    Nm "Fine."
    Nm "Don't get mad, but-"
    Nm "I dreamed that I was at work and our relationship lowered both of our productivities."
    Nm sad "I hope you're not mad."
    c "I'm not."
    if job == "police":
        c "In fact, I believe this actually happened. Isn't that why we got separate offices?"
        Nm normal "Oh yeah."
    else:
        c "In fact, I've been having similar dreams myself."
        c "This might've happened in another timeline."
        Nm normal "Maybe."
    scene np5e with fade
    c "We're here."
    scene o3 with fade
    play sound "fx/door/door_open.wav"
    c "I was actually getting a little chilly."
    Nm "Are you cold?"
    c "I'm fine now."
    m "Despite what I said, she gave me a hug before we went inside."
    c "I needed that. Thank you."
    Nm "You're very welcome!"
    play sound "fx/door/door_close.ogg"
    $ renpy.pause(1)
    queue sound "fx/switch.wav"
    $ renpy.pause(0.5)
    scene o2
    play music "mx/serene.ogg" fadein 1.0
    m "Finally home. If I stayed out any longer I would've started shivering."
    scene eckkitchenx with fade
    $ renpy.pause(0.5)
    m "I made us a quick dinner."
    scene bath with fade
    play sound "fx/shower.ogg"
    $ renpy.pause(0.5)
    m "Then, I hit the shower."
    stop sound fadeout 1.0
    scene eckannabedroom2 with fade
    $ renpy.pause(0.5)
    m "Then, bedtime."
    m "But not before Naomi wanted to tell me something."
    show naomi smile with dissolve
    Nm "Now that we're in the same bed, do you want to take our relationship to the next level?"
    $ asked_once = False
    jump choice2
label naomi_meeting:
    play music "mx/warming.ogg"
    scene ecknaomiaptoutside with fade
    c "I'm surprised there's still some daylight outside. I must've gotten out early."
    c "Well, this is her apartment."
    play sound "fx/knocking1.ogg"
    $ renpy.pause(2)
    Nm "Coming!"
    play sound "fx/door/door_open.wav"
    $ renpy.pause(1)
    show naomi normal with dissolve
    Nm "Welcome, [player_name]. Come in!"
    scene ecknaomiapt01 with fade #main room
    m "I look at the clock."
    $ activities.append("naomi apartment")
    m "Only 5:06 PM. It's not as late as I thought."
    c "It's pretty early for you. Don't you usually get out later?"
    show naomi normal with dissolve
    Nm "I got out at my normal time for once."
    Nm smile "It is so much better when I don't have to stay late."
    if job == "police":
        Nm "Thanks to having you in the force, we could finish the paperwork much faster."
    else:
        Nm normal "There was the robbery, but not much else. It was unusually quiet."
        if shopped:
            c "Robbery?"
            Nm "A robbery at the orphanage."
            c "I see."
    c "Did you have anything planned?"
    Nm normal "Not really."
    Nm "Do you have any ideas?"
    c "Hmm..."
    c "How about we watch another movie together?"
    Nm blank "I was hoping to do something a little more... romantic."
    c "Do you have any romantic movies?"
    Nm normal "Actually I might. Let me check."
    hide naomi with dissolve
    m "She looks through her collection, for anything that may be fitting for couples."
    Nm "Aha!"
    show naomi smile with dissolve
    Nm "You'll like this one."
    Nm "Lover's day is coming up, and the male has no idea what to get for his partner."
    c "Lover's day?"
    Nm "It's where one dragon asks his or her crush to be their lover. Often involving flowers and/or chocolate."
    c "We have somethng similar, but we call it Valentine's Day."
    Nm "Our societies really are similar, aren't they?"
    c "It seems like it."
    Nm normal "Anyway, he spends the entire week trying to find the perfect gift for her."
    Nm smile "But you are the perfect gift to me."
    c "Aww."
    c "That does sound interesting, though."
    Nm normal "Yeah, it's really popular."
    Nm "Can you get the snacks while I set it up?"
    c "Sure."
    scene ecknaomiapt02 with fade
    m "I remember she said they're all in the fridge."
    m "There's juice, candy, and lots and lots of popcorn."
    c "Who keeps popped popcorn in the fridge?"
    c "Only Naomi, I guess."
    m "I keep it in the microwave for a short amound of time to warm it up, but make sure not to burn it."
    scene ecknaomiapt03 with fade
    show naomi normal with dissolve
    Nm "I already set it up."
    c "The snacks are ready."
    Nm "Good."
    m "For the true theater experience, she turns off the lights and closes the curtains."
    stop music fadeout 1.0
    scene black with fade
    $ renpy.pause(3)
    play music "mx/warming.ogg"
    scene ecknaomiapt03 with fade
    m "The movie ended up being more interesting than it seemed."
    m "It started with the usual trope, male dragon sees nothing he likes."
    m "But then it ended with the female being kidnapped and her rescue is the greatest gift she could recieve."
    c "That was amazing!"
    show naomi smile with dissolve
    Nm "There's a reason it's so well liked."
    play sound "fx/stomach_growl.mp3" #credit to pixabay.com
    m "All of a sudden, my stomach started growling."
    c "I'm getting pretty hungry, how about you?"
    Nm normal "Yeah, I could eat, myself."
    c "I'll cook us something."
    Nm "Thank you!"
    scene ecknaomiapt02 with fade
    m "I went with beef and vegetables. Something we can both enjoy."
    play sound "fx/fry.ogg"
    m "I put in the meat snacks and chopped up vegetables into the frying pan."
    m "And this time, I made a large enough portion for her, knowing that she's several times my size."
    stop sound
    m "It came out pretty well."
    scene ecknaomiapt01 with fade
    show naomi normal with dissolve
    m "When it was ready, I set the plates down and called Naomi to tell her that it was ready."
    c "Bon appétit!"
    Nm "Smells good."
    m "We both took a bite out of our foods. Naomi's reaction shocked me."
    Nm "[player_name[0]]-[player_name], this is-"
    Nm crysmile "This is the best thing I ever tasted!"
    c "I'm so glad you like it!"
    m "She tried wiping the tears in her eyes."
    Nm slsmile "That's the understatement of the century!"
    Nm "I never get to enjoy home-cooked meals. I'm always too busy."
    c "I could make them more often."
    Nm crysmile "I would love that."
    Nm "Come here!"
    play sound "fx/silence.ogg"
    queue sound "fx/silence.ogg"
    queue sound "fx/silence.ogg"
    queue sound "fx/kiss.wav"
    m "I walk up to Naomi, and she gives me a kiss."
    Nm slsmile "I love you, [player_name]."
    c "I love you too, Naomi."
    c "By the way, can I use your shower?"
    Nm smile "Of course, just meet me in the bedroom after. I have a surprise for you."
    scene black with fade
    play sound "fx/shower.ogg"
    m "I took a quick shower, eager to see what the surprise is."
    if sunburn:
        if "aloe" in items or job == "assistant":
            m "My neck no longer hurt when it was washed."
            m "I look in the mirror and found out my sunburn had healed."
        else:
            m "I was still sunburned, so I had to be careful with washing my neck."
    stop sound
    image naomi_bedroom_day = "bg/bedroom1.jpg" #naomi bedroom image is from Ruikiredwolf on steam, give credit if you use it
    image naomi_bedroom_night = "bg/bedroom2.png" #same image but with brightness and exposure turned way down
    scene naomi_bedroom_night with fade
    m "Just like she promised, she was there waiting for me."
    show naomi smile with dissolve
    $ asked_once = False
    Nm "Are you ready for some fun?"
    jump choice2
label choice2:
    menu:
        "Yes":
            c "Yes, yes I am ready for whatever you have."
            Nm "Then come and get some of me."
            $ activities.append("sex") #call it explicitly named if you want, but the average player won't look at the code
            hide naomi with dissolve
            m "I stripped off my clothes."
            m "We spent the next hour jumping in the bed."
            m "By the time we finished, I was sweating bullets. But it felt great!"
            c "That was amazing!"
            show naomi slsmile with dissolve
            Nm "I know. I felt the exact same way."
            Nm sleep "We should probably get some sleep now. It is getting late."
            c "Good idea."
        "No":
            c "Sorry, but no. Now that we have all the time in the world, we don't need to rush."
            Nm normal "That's fine. We can start when you're ready."
        "Are you implying what I think you're implying?" if not asked_once:
            Nm "Maybe. That depends on what you think I'm implying."
            m "I've only known her for a few months. Am I finally ready to sleep with her for real?"
            $ asked_once = True
            jump choice2
    if "player apartment" in activities:
        Nm smile "By the way, I have something planned next time we're free."
        c "Ooh, what is it?"
        Nm "It's a surprise."
        c "You and your surprises..."
        Nm "You know me too well that I wouldn't reveal it."
        c "That I do."
    c "Good night, Naomi!"
    Nm sleep "Good night, [player_name]."
    #when part 2 comes out, you can hook off here
    scene black with fade
    stop music fadeout 1.0
    $ renpy.pause(3)
    play sound "fx/system3.wav"
    s "Part one ends here. Part two will be coming eventually, don't worry."
    s "For now, this is the end."
    jump ml_main_menu
    scene naomi_bedroom_day with fade
    #if said yes, talk about last night in the second part