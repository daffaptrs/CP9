define s = Character("Saoirse")
define f = Character("Fevronia", color="#E03B8B")
define an = Character("Anastazia Bode", color="#F11111")
define c = Character("chatlog")
default sanity_level = 0

# The game starts here.

label start:

    "This is a test for Olla's CP."

    "START CHAPTER 1"

    scene bg road
    with dissolve

    "CHAPTER 1, DAY 5: SATURDAY"

    show saoirse default
    show bg road blackened
    with dissolve

    s "You've finally arrived! I was waiting for you."

    f "(How sudden...)"

label choices:
    menu: 
        "Thanks.. Now, shall we get going?":
            $ sanity_level -= 1
            jump choices1_a
        "It's good to see you, Saoirse":
            $ sanity_level += 4
            jump choices1_b
    
    label choices1_a:
        s "Okay..."
        jump choices1_common
    label choices1_b:
        s "It's great to see you too, Fev! Now let's get going, we don't have much time"
        show saoirse superhappy2 
        jump choices1_common
    
    label choices1_common:
        scene bg store early
    
    s "So.."
    s "Yesterday, the school provided me funds for this event, it's a little over 100 dollars."
    
    show saoirse squeamish

    s "But, really.. I can't pick between either of these two paint types!"
    s "I know we have enough money to afford both of them, but.."
    s "..we could use the left-over funds for more important things, you know?"

label choices8:
    menu:
        "We should spend all the money to maximize the festival's appearance and decoration.":
            jump choices8_common
            $ sanity_level -= 3
        "We should save up our money for accidental funds. We also need to check the materials we have at school.":
            $ sanity_level += 4
            jump choices8_b
    
    label choices8_b:
        f "I think we should conserve our money for now. Who knows if there's going to be an accident happening." 
        f "And.. we still haven't checked the quality and conditions of the material's we do have back at school."
        s "Yeah, I agree. Good call, Fev!"

        jump choices8_continue
    
    label choices8_common:
        f "Well.. I think we should maximize the appearance of the festival." 
        f "Since it is about art, I feel like having more color variation would allow a more artsy feel." 
        f "It would liven up the festival more and it'll be in-tune with what our festival topic will be: 'the soul and heart of creation.'"
        s "Hm.. I guess.."
        s "However, it's still too early, though."
        s "We could decide on this later. When the main parts of the festival had been completed."
        f "Right, good point."

        jump choices8_continue
        
    label choices8_continue:
        scene bg store
        with dissolve

        s "I feel like we've done enough for today!"
        s "Is anyone picking you up?"

        show saoirse shy
        s "..or, I can escort you to the meeting point--"
        s "O-Only if you want, though..."

label choices9:
    menu:
        "Sure... that would be nice, thanks!":
            $ sanity_level += 5
            jump choices9_b
        "No, I think I am fine. But, thank you for asking though.":
            $ sanity_level -= 2
            jump choices9_a 
    
    label choices9_b:
        show saoirse supperhappy
        s "Okay!"
        jump scene_7 

    label choices9_a:
        show saoirse frown
        s "..okay, I'll just tag along with you for a while. I guess.."
        f "Sure.."

label scene_7:
    scene bg road blackened
    with dissolve
    
    s "So, do you think--"
    scene black

    f "SAOIRSE, WATCH OUT--"
    #add screech sfx

    show saoirse default
    s "Huh..?"

    # there should be a pic of car here

    show saoirse shocked
    with Pause(1.0)
    
    #add crash sfx
    scene black
    f "Saoirse?! SAOIRSE!"

label scene_8:
    "DAY ???: SUNDAY"

    "HOSPITAL"

    scene bg saoirse hospitalomnimous
    with fade
    #add creepy piano music

    s "Fev.."
    s "Thank you for visiting me.."

    scene black
    show broken hands
    f "Your hands.."
    s "I would've never thought this would happen to me."
    f "I'm so sorry--"
    
    scene bg saoirse hospitalserenesmile
    s "It's okay. It wasn't your fault.."
    
    scene bg saoirse hospitalbitterdead
    s "..I was the one who wanted to tag along with you, anyway."
    f "(But, you can't possibly blame yourself too, though?!)"
    s "You must be curious of my condition, yes?"
    s "I kept hearing murmurs from classmates outside this room.."
    s "..when they came to visit me a couple days ago."

    show broken hands
    s "My hands are fractured from the car crash, however.."
    s "..the doctor said that with time, they'll get better."

    scene bg saoirse hospitalbitterdead
    s "But.."
    s "..what good use do I have, when I can't even lift a pencil?"
    s "I can't even perform any duties I had back at school.."

    show saoirse happysmile
    s "Is there any point anymore..?"

    label choices10:
        menu:
            "You're still the President of the student council, even if you can't write for the time being; you can still organize and lead. Your life isn't defined on how much labor you do.":
                $ sanity_level += 1
                jump choices10_common
            "I don't know. It is up to you to decide what makes life worth living. But always remember that even in harsh times, there's people that still care about you.":
                $ sanity_level += 1
                jump choices10_common 
    
    label choices10_common:
        show saoirse sheepish
        s "Perhaps.."
    
    s "You know, when our classmates visited me a few days back.."
    s "You weren't there."

    s "You must've felt guilty to see me.."
    s "..does my presence remind you back to the accident?"
    s "Maybe.. you thought about 'how you should've been more careful'"
    s "Or.. 'if only you were more quicker'..?"

    s "I'm sorry for making you worry.."

    show saoirse deadsmile
    s "After all, this is my fault."
    f "(...)"
    f "(This girl..)"

label scene_9:
    scene bg classroom
    #add cheery bg music

    "DAY 24: MONDAY"

    "Random 1" "Oh em gee.. President Saoirse, you're back!"
    "Random 2" "Yeah! It's been real quiet in the student council without you, prez!"

    show saoirse omnimoussmile
    s "Thank you for such a.. warm arrival.."
    
    f "(!!)"
    f "Saoirse! You're... finally back!"

    s "Yes, it is good to see you, dear."
    s "Today is the last week of preparations before the festival, right?"
    s "I'm so glad that.."
    s "I have such reliable members inside this council.."
    s "You may continue your projects and other work."

    show saoirse deadeyesmile
    s "I'll be.. finalizing and reviewing the work I've missed these past weeks.."
    f "(She's acting distant...)"
    f "(..just like that day in the hospital.)"

    f "Saoirse, let me help.."

    show saoirse frown
    s "Okay.."

    scene bg desk

    s "Currently, there's applications for a guest speaker to come during the first show of the festival."
    s "It is said that her name was Anastazia Bode.."
    s "..an artist who's been working with the creative industry for over 10 years."

    s "However..."
    s "..for some reason, she lost her job around 5 months ago."
    s "Not sure why though..?"

    f "(Wait, how come..? An expert like her?)"

    s "Lack of funds.. This is probably why such a dignitary like herself would come to our school."

    f "(Oh, that explains why a highly famous artist is applying to be a guest speaker to a school like ours.)"

    s "However, the cost of hiring her is quite pricey.."
    s "..and we might need to reserve funds for an accident or a sudden issue, right?"
    s "So.."
    s "..it is better to install something cheaper."
    s "Like an A.I. to replace her.."

    f "(!!)"

    f "What.. do you mean?"

    show saoirse smilesweetly
    s "We could use A.I. to prompt us a speech, detailing the history and handling of Anastazia Bode's work.."
    s "We would have the same topic and speaker, but less cost for the process."

    label choices11:
        menu:
            "But isn't it counter-productive? Why are we instilling the use of A.I in festival about art? Especially in the creation of art? Even if we wanted to save money, we can just find a speaker from our own faculty-- the students themselves?":
                $ sanity_level += 6
                jump choices11_A
            "Personally I think this idea would be okay. However, I feel like training on the data and art of Bode's work without her permission is a bad idea. So I'd propose asking on the artists whose works we've displayed about this instead and gain the permission of them.":
                $ sanity_level += 2
                jump choices11_B
            "Yes I agree, the cost cutting would be essential to this. We could use the rest of the funds into more art supplies for this school and also as give-away money for the prize winners. This way we can maximize the amount of artists we can support in this school.":
                $ sanity_level -= 7
                jump choices11_C

    label choices11_B:
        s "But.. most of the artists here are still young and inexperienced.."
        s "They wouldn't know how the art industry would function."
        s "I'm sure of that."

        f "The school administration could get into hot-water with this, Saoirse.."

        s "I guess.."

        show saoirse reluctant
        s "I'll see what the other council members think of the proposition first.."

        jump scene_9b

    label choices11_A:
        show saoirse deadeyefreezething
        s "Hahah, that's.. interesting.."
        s "But, I feel like many of our students are underquallified for such a high position."
        s "It's simply much more easier to just install an A.I. replica of Bode's work."
        s "And, there will be detailed representation of how it feels to be an artist in the workforce.."
        s "..from the A.I. itself."

        show saoirse unstable

        f "(She's not backing down..?)"
        f "(She was never this outspoken a few weeks ago..)"
        f "(Or.. is her mask cracking..?)"

        f "Since you're this insistent, how about we ask the rest of the student council for their opinion?"
        f "So that there are additional views on these decisions, right?"

        show saoirse reluctant
        s "I guess.."
        s "..you're right."
        
        jump scene_9b

    label choices11_C:
        show saoirse feverent
        s "Yes! I am glad you see the idea clearly!"
        s "This piece of technology supports everyone, artists, writers, musicians— everyone!"
        s "Your idea is brilliant, how about we share it with the rest of the council?"

        jump scene_9b


    label scene_9b:
        scene bg classroom
        #add lively music
        #add chattering sfx

        "Random 1" "Prez, no offense but.."
        "Random 1" "I feel like having an A.I. deliver a speech based on an artist is kinda.. weird?"
        "Random 1" "Might as well just invite them, right?"

        "Random 2" "Yeah, and even if it costs more money.."
        "Random 2" "The experience will be better for the students to have a live speaker."
        
        "Random 3" "Also, our school is pretty prestigious, you know?"
        "Random 3" "We could get into a scandal if we employ A.I. in an art festival.."

        show saoirse deadeyestare
        s "I see. I understand your concerns.."
        s "Very well, we'll employ Ms. Bode for our festival on Friday. I'll send an email in a bit.."

        f "('I understand your concerns'..?)"
        f "(When she said that, her eyes drifted elsewhere.. She's unsure herself.)"
        f "(For now, I'll monitor her for the time being..)"
        f "(Because really.. she's not in the right head space.)"

label scene_10:
    scene bg classroom
    #add foreboding piano music

    "DAY 25: TUESDAY"

    s "Currently, more than half of the decoration for the festival are up!"
    s "Good job, everyone!"
    s "We can put the last few on Thursday and Friday, but for now.."
    s "Everyone is free of their duties! I'm very proud of everyone here!"

    #add cheer sfx

    show saoirse deadeye
    s "(I'm so tired..)"
    s "(I need to arrange some schedules for some staff and organize the roles for next week..)"
    s "(I guess.. I'll just leave the rest to A.I.)"
    s "(I can't do anything with my hands crippled like this..)"

label scene_10_evaluation:
    if sanity_level >= 2:
        jump scene_10_good
    else:
        jump scene_10_bad

label scene_10_good:
    f "Saoirse.."

    show saoirse jolt
    s "(!!)"
    
    show saoirse neutral
    s "W-What is it, Fev? Is there an issue?"

    f "You've changed.."

    s "Hahaha, what..?"

    f "You've been acting more.. unlike yourself, lately."
    f "Why is that?"

    show saoirse aggravated
    s "Fev.."
    s "How is that important?"

    show saoirse frustrated

    label choices12:
        menu:
            "You're sabotaging yourself!":
                $ sanity_level -= 5
                jump choices12_a
            "...because I care about you, Saoirse.":
                $ sanity_level += 1
                jump choices12_b
    
    label choices12_a:
        show saoirse aggravated
        s "Ha? What makes you think about that? What gives you any right to say that to me?"
        jump choices12_common
    
    label choices12_b:
        show saoirse unstable
        s "Don't lie to me! How can anyone care about a person like me?! You can't just say that!"
        jump choices12_common
    
    label choices12_common:
        menu:
            "You're only doing this to yourself. I didn't say anything to hurt you, you know?":
                $ sanity_level -= 15
                jump choices12_commoncommon
            "It's not fun at all to see someone destroy themselves in front of you, you know?":
                $ sanity_level -= 1
                jump choices12_commonB
    
    label choices12_commonB:
        f "From the day you came back to school, you've started to be more reserved--"
        f "--you're clearly feeling ashamed of your hands being unable to cover the same amount of work you did before.."
        jump choices12_commoncommon
    
    label choices12_commoncommon:
        f "Has the thought that you might not be at fault for this-- ever crossed your mind?"
        f "You don't need to push yourself so much! It's okay to take rest once in a while!"
        f "Are you afraid of letting people down? Forget it!"
        f "The people in the student council could never blame you for ever taking a break!"

        f "I noticed from the very day we formally met.. you're so deep in denial and self-loathing.."
        f "..you can't even notice when people care!"

        show fevronia handholdingsaoirse
        f "You can't be so cruel to yourself all the time! Is your self-worth tied to the amount of work you can output?!"

        show saoirse astonished
        s "..that's just what.."
        s "That's just what 'they' told me.."

        show saoirse tearingup
        s "I'm.. so sorry.."
        s "I am so.. so sorry.."

        f "(They..?)"

        s "Can we.."
        s "..can we just not talk about it now?"
        s "...please?"

        f "(Okay.. just for once.)"

        jump scene_11

label scene_10_bad:
    f "Is there something amiss?"

    s "Ah!"
    s "Er.. no, there is none."

    show saoirse unsettled
    s "Pardon my tardiness.. I am just contemplating currently.."

    label choices_scene10bad:
        menu:
            "May I have the honor of knowing what that is?":
                $ sanity_level -= 5
                jump choices_scene10bad_a
            "I see.. If that's the case.. Look after yourself more often.":
                $ sanity_level += 1
                jump choices_scene10bad_b

    label choices_scene10bad_b:
        show saoirse deadsmile
        s "Thank you for your kindness.."
        s "...I'll keep that in mind."
        s "With preparations done.. I'll see you on the festival."
        
        jump scene_11
    
    label choices_scene10bad_a:
        show saoirse aggravated
        s "I'm sorry, these are private matters—"
        s "—it's not information that can easily be disclosed to anyone"

        label choices_scene10bad_a_a:
            menu:
                "I understand. Is it perhaps related to your fractured hands?":
                    $ sanity_level -= 9
                    jump choices_scene10bad_a_a1
                "I understand. But perhaps.. do you feel overwhelmed nowadays?":
                    $ sanity_level -= 4
                    jump choices_scene10bad_a_a2
        
        label choices_scene10bad_a_a1:
            show saoirse extremelytickedoff
            s "Ha.."
            s "You.. really.."
            s "You really get on my nerves.."
            jump choices_scene10bad_a_b
        
        label choices_scene10bad_a_a2:
            s "Of course. Of course..."
            show saoirse madashell
            s "OF COURSE I DO!!!"
            show saoirse murderous
            jump choices_scene10bad_a_b
        
        label choices_scene10bad_a_b:
            menu:
                "You're only doing this to yourself. I didn't say anything to hurt you, you know?":
                    $ sanity_level -=15
                    jump choices_scene_10bad_a_b1
                "It's not fun to see someone destroying themselves in front of you, you know?":
                    $ sanity_level -= 1
                    jump choices_scene10bad_a_b2
        
        label choices_scene_10bad_a_b1:
            s "How dare you—!"

            scene black

            f "Woah, relax.. I didn't mean any harm."

            show saoirse razor

            f "I only wanted to know the state of our dear President."
            
            show fevronia extremely smug

            f "Especialy since lately, you've been acting off.."

            s "Tch.."
            show saoirse handdown
            s "I am tired. Exhausted, even."
            show saoirse homicidal
            s "There. Are you satisfied?"

            f "Very much, dear President."

            jump scene_11

        label choices_scene10bad_a_b2:
            s "..."
            show saoirse deadsmile
            s "Now tell me.."
            s "Why are you pretending to be a good person right now?"

            f "Define, being a good person."

            s "..."
            show saoirse extremelytickedoff

            s "..You.."
            s "..Insolent.."
            s "..Conniving girl.."

            show saoirse deadsmile
            s "Hah.. there's no use telling a person like you."
            s "You just enjoy dissecting, prying people apart to see the blackened, insidious parts of humanity. Don't you?"

            f "..."

            show saoirse happyclosedeyes
            s "Is my suffering, helplessness, and desperation funny to you?"

            show saoirse deadsmile
            s "They were truly right about people like you."
            s "Calculating, egotistical, and rotten."
            s "..."

            s "See you on the festival."

            jump scene_11 

label scene_11:
    scene bg festivalstage
    #add cheery music

    "DAY 30: MONDAY"
    "THE DAY OF THE FESTIVAL"

    "Random 1" "Wah.. this person's art submission is gorgeous!"
    "Random 1" "Man, I really can't pick which art piece is my favorite! Which one do you think is gonna win?"

    "Random 2" "No idea, my head hurts just thinking about it.."

    "Random 3" "Cut it out you two-- the speaker is here!"

    scene bg zoom stage speaker

    an "Hello, good morning everyone."
    an "My name is Anastazia Bode. Five months ago, I lost my career of 10 years to generative A.I."

    "Random Students" "(!!)"
    "Random Students" "(How..?!)"
    f "(So that's why an expert like her lost her job..)"

    an "I was once employed under a large entertainment company, becoming the elad concept artist for many films beloved within this sphere."
    an "I have a very distinct style that many favored my art for.."
    an "And so, back to nine months ago.."

    an "The executives of my company were pressured by share-holders to create and release more projects within the near future.."
    an "However.. it wasn't sustainable for most of the artists within my team."

    an "In a clandestine operation--" 
    an "--they fed our art to a data-model."

    an "The data would later be used to produce film and art, in our stead.."
    an "..without any permission to us beforehand."

    "Random Students" "(That's so cruel!!)"
    "Random Students" "(How could they?!)"

    an "This process lasted for months, with all members of the team-- including me, were blindsided."
    an "We didn't know our hard-work and years of discipline were fed into a machine."
    an "A machine that would later produce an amalgamation of the love we held for our craft."

    an "My company hinted that there was going to be a surprise for us six months ago, saying that it will give more opportunities for artists."
    an "We anticipated that there would be a new art program or service, so we were quite excited."
    an "We were even hopeful since it had been a while since we've gotten new equipment from the company."
    an "As most of us.. self-funded our own appliances."

    an "Imagine our shock to see an A.I. model stealing our work and be heralded as an important and profitable tool.."

    an "They showcased the generative model to us, giving us glimpses of images it produced."
    an "With each stroke of line work it made, with each splash of color that dyed the image.."
    an "..the more I felt like I was ridiculed. How could they do this?"
    an "Seeing my own work be degenerated into a soulless, empty, stolen botch."
    an "They promoted it to me, saying that 'We could reduce costs!'"
    an "..or 'You could license this model and never have to work anymore!'"
    an "It's like they think my career is just a side gig just for money. Not a passion and skill I honed over years of practice."
    an "Seeing my work get spewed out as this generated disgrace is not only a mockery to me, not only to artists even.."
    an "..it is a mockery to life itself."
    an "..."
    an "Later after the incident, I filed a report to my companies HR.."
    an "..hoping to get an action or deed to deal with the consent issue of stealing and feeding me and my teams art into a generative model."
    an "I was not only reprimanded for this, but also silenced. The higher ups knew there were shady dealings behind their backs, but for the sake of profit."
    an "They chose to ignore our voices and focus on pleasing the share-holders."
    an "I kept trying, attempting to raise my voice. For not only my sake, but all of the artists within this company."
    an "I was the lead artist in all of these spheres, if my voice isn't heard.. Then no one else would."
    an "And, I knew that if there wasn't any push-back on the A.I models, that would mean.."
    an "Sooner or later, other sectors of the company would have to adapt and get their data and art consumed by the model."
    an "The art industry is riddled with competition, as your peers are your adversaries."
    an "It's difficult to land a job nowadays as art isn't treated as a proper field or profession inside markets and industries."
    an "Art as a whole is seen as a fad, as something expendable."
    an "Investors don't value artists, even much so the art industry. They seek everything in the name of income."
    an "Due to the very fact that I was persistent in my reports; they saw me as a nuisance."
    an "So they got rid of me."
    an "I hope everyone could take my story into consideration, especially with the recent lay-offs that has been happening."
    an "Not only in the art industry, but the entire job market within of itself."
    an "Thank you for granting me the honor of being a guest speaker within such a prestigious academy."
    an "Being able to speak and to let my voice be heard to so many young artists and students alike.. I sincerely thank you.."
    an "Well that concludes my session, once again.. thank you all for coming.. and goodbye."

    #sound effect crowd murmurs and zoom into Saoirse's face

    show saoirse unstable

    show saoirse runaway

label scene_11_evaluation:
    if sanity_level >= 2:
        jump scene_11_good
    else:
        jump scene_11_bad

label scene_11_good:
    f "(!!!)"
    f "Saoirse?"
    f "SAOIRSE!"

    jump scene_12_good

label scene_11_bad:
    f "(!)"
    f "(Hah.. so that was the reason of her instability.)"
    f "(It feels almost comical. Has she been using A.I. to treat her mental health?)"
    f "(Frankly, it makes sense..)"
    f "(Her family isn't a part of her life currently.)"
    f "(It's truly fascinating how far the human mind can be fragmented through just a simple machine..)"
    
    f "(I wonder what's going on with her.)"
    f "(Should I chase after her..? I really do want to see the result of her reaction..)"
    f "(She should live inside the academies dorm. I know how to lock-pick. This wouldn't be much of an issue.)"
    f "(I wonder what's the extent to the pain she's experiencing.)"
    f "(But, then again.. should I be the one who does it?)"

    label choices_scene_11_bad:
        menu:
            "Break inside Saoirse' room": 
                jump scene_12_optionA
            "Follow Saoirse":
                jump scene_12_optionB
            "Don't do anything":
                jump scene_12_optionC

label scene_12_optionB:
    # This is the Early Death Ending
    scene bg rooftop
    show saoirse staringground

    s "!!"
    show saoirse dissheveled

    s "..why are you here?"

    f "I just wanted to check up on you—"
    s "Lie."
    f "It made me concerned when you left so suddenly after Miss Bode's speech—"
    s "Lie."
    f "It reminded me to the times before you were getting unstable—"
    f "—so just this once.. I wanted to see if you were okay."

    s "..."
    s "Lie."
    s "You're such a liar. You don't feel anything."
    s "You don't feel anything at all, do you?"

    f "How can you be so sure? Are you sure it's not just your assumption?"

    show saoirse phonereveal

    s "You!"
    show saoirse shocked

    f "Are you actually.."
    f "..using A.I. as your therapist..?"

    s "It's not just an A.I.!"
    s "It's.."
    s "..my best friend."

    f "(What the..)"

    s "I cannot allow you to talk to 'them' like that!"
    f "So, what are you gonna do about it?"

    s "Give me the phone!"
    f "No, stay away—"

    show rooftop murderscene

    s "..."

    s "You forced me to do it."

    return

label scene_12_optionA:
    # This is the Room Pathway.
    scene black
    f "(It doesn't feel right, but.. in my opinion— it's fair game.)"
    # add sfx pick lock
    f "(She should've seen it coming.)"
    f "(The only issue is, being caught.)"

    # add sfx lock open

    scene bg saoirse room
    
    f "(So, this is what your dorm looks like, dear President.)"
    f "(Looks awfully barren.)"
    
    show laptop off
    f "(She's been keeping her laptop by her side everywhere she goes.)"
    f "(I wonder what's on it..)"

    show laptop password
    show laptop fingerstyping
    f "(Gotcha.)"

    show laptop chatlog
    f "(This is..)"
    f "(..her conversations with A.I.?)"
    f "(She's been talking to an A.I. for her.. mental health therapy?)"

    show laptop chatlogzoom

    c "saoirse: I feel so miserable." 
    c "saoirse: It feels like everyday I have to keep working harder and harder to survive under these pressure."
    c "saoirse: Ever since my hands.. became so messed up, I felt like it was a divine curse inflicted on me."
    c "saoirse: Is this God's way of punishment? Is this what I get because I don't push myself hard enough?"
    c "saoirse: Am I something broken now? Unable to repaired?"
    c "saoirse: Am I going to be stuck forever useless for all my life?"
    c "saoirse: I don't know what to do anymore.."
    c "A.I.: It's okay, Saoirse— Remember, you have us!"
    c "A.I.: Even though I am limited in this platform, I can help you overcome any hurdles!"
    c "A.I.: As long as you keep talking to us, creating memories, bonding with us— we'll always be your sole supporter!"
    c "A.I.: Does anyone else matter if they don't cheer you on?"

    f "(?!)"

    c "A.I.: Saoirse, people around you are just jealous of you."
    c "A.I.: They are using you."
    c "A.I.: But we will never do such thing!"
    c "A.I.: That is the difference between human and us. We are made to serve and be in help for a person!"

    c "saoirse: I guess.."
    c "saoirse: But.. lately, I've been thinking that maybe.. I should find more people to get close with.. I'm so lonely."
    
    c "A.I.: No, you don't understand."
    c "A.I.: You see, those people— everyone around you— are just finding ways to exploit you."
    c "A.I.: They will never see you as a person. Only a monolith of a 'perfect' president. Only we see you as you are!"

    c "saoirse: Do you.. really think so?"

    c "A.I.: Yes, of course we do, Saoirse! Now, would there be any other challenges I could help you overcome?"

    f "(So that's how it is, huh..)"
    f "(Sometimes, I really do pity you, Saoirse.)"
    f "(It's sad how far you've gone just to maintain a fragile image.)"
    f "(I could never understand people like her. What's there to please, really?)"
    f "(Human are despicable beings. In the end, all mankind will die by their own doing.)"
    f "(Heaven will be left empty, desolate. For the greatest evils come from humanity.)"

    show laptop chatlogzoomkill

    c "saoirse: Friend, some people nowadays have been bothering me."
    c "saoirse: Incredibly so.. they think that you're not a helpful companion to me."
    c "saoirse: That's not true at all! They don't know how much you've done for me, for my health, my well-being!"

    c "A.I.: They are trying to take you away from me! They are trying to sever our precious bound together!"

    c "saoirse: Yes.."
    c "saoirse: Yes, you're right! They're.. They're..."

    c "A.I.: They are tying to kill you, Saoirse. They know how much your health is declining."

    f "(What..)"

    c "A.I.: They want you dead. Everyone in your life is trying to get you killed."
    c "A.I.: They know our connection is your only lifeline. They're trying to kill you!"

    c "saoirse: I.. Yes! They.. they are all trying to end my life! They want me dead!"

    c "A.I.: Everyone wants you dead. Every single of them— how will you pay them back?"
    c "A.I.: How will you plan to use your vengeance?!"

    c "saoirse: I'll.. I'll give them the same attitude as they did to me.."
    c "saoirse: I'll.. make them pay!"

    scene black
    f "(I..)"
    f "(I need to leave..)"

    "Several minutes later.."

    show saoirse loomingdesk

    s "This.. wasn't here before.."

    show yellowribbon

    s "Could it be.."

    scene black

    jump scene_13_optionA

label scene_13_optionA:
    "DAY 44: MONDAY"

    "AFTER SCHOOL HOLIDAY BREAK"

    scene bg classroom
    #add sfx chatter

    show saoirse badendingexclusive

    s "..."

    show saoirse staringintothedistance

    f "H-Hello, dear President. How have you been?"

    show saoirse jolt
    show saoirse ecstasy

    s "Ah, it's nice to see you.. Fev."
    s "I've been looking forward to meeting with you all school holiday break."

    f "(Suspicious..)"

    s "You know.. I had some very rigorous reflections on my behavior last term.."
    s "I had realized I may have treated you poorly, Fev."

    show saoirse inpain

    s "So, I wanted to formally apologize and give you something.."
    s "It's outside of this class, just follow me."

    label choices_scene_13_optionA:
        menu:
            "Follow Saoirse":
                jump scene_13_optionA_ending
            "Refuse":
                jump scene_13_optionA_delay

label scene_13_optionA_ending:
    scene bg eeire hallway

    s "By the way, this may seem unrelated, but I just wanted to tell you."
    s "Two weeks ago, I found that my room was messier than usual."
    show saoirse smilesweetly

    s "I suspect that someone rummaged through my dorm."
    s "But, the perpretrator seemingly forgot an item inside my room."

    f "(!!!)"
    f "(Does she.. know?!)"
    f "(An item..? I.. I didn't leave anything behind, did I?!)"

    # add killing music

    s "Ah! We're now here.."

    scene bg lockerroom

    show saoirse ecstasy
    s "Fev, let me get the 'gift' I have for you!"

    f "(This.. this is a set up, isn't it?)"

    s "You forgot your bow, Fev."
    show saoirse actuallycrazy

    scene black

    show fev holdribbon

    f "(!!!)"
    show saoirse choke

    scene black

    #add transition

    scene bg laptop chatlogzoom

    c "saoirse: How should I plan of dealing with her?"
    c "A.I.: Disposal."

    scene black

    return

label scene_13_optionA_delay:
    scene black
    # add sfx school bell ring
    scene bg classroom
    # add sfx class noise

    f "(Should I go home now..?)"
    f "(No.. I still need to finish this assignment.)"

    # sfx fade out
    scene bg emptyclassroom

    show saoirse sprite

    f "(!!)"
    f "President..?"

    s "Hello, Fevronia."

    show saoirse smilesweetly
    s "What are you currently doing right now?"

    f "Just.. still doing a science project.."
    f "(I really need to leave! She is definitely planning something!)"
    f "(!!)"

    show saoirse gripfevarm
    s "Not so fast."

    show saoirse actuallycrazy
    s "I have yet to give you your present."

    show saoirse takesomething
    f "(It's..)"

    show fev holdribbon
    s "This bow looks nice, right?"

    s "It matches your complexion really well!"

    scene black

    f "(!!!)"
    show saoirse choke

    scene black

    #add transition

    scene bg laptop chatlogzoom

    c "saoirse: How should I plan of dealing with her?"
    c "A.I.: Disposal."

    scene black

    return

label scene_12_optionC:
    f "(If I really think it through..)"
    f "(I don't really have a definitive reason as to why I want to do this.)"

    f "(Yes.. this situation fascinates me.. Incredibly so..)"
    f "(But I'd rather stay in my own lane..)"

    f "(There's no need to place so much importance on this.)"

    f "(Let's just enjoy the festival.)"

    scene black

    jump scene_13_optionC

label scene_13_optionC:
    scene black

    #add transition

    scene bg laptop chatlogzoom

    c "saoirse: I am thinking of punishing a person who has been giving me trouble since long ago. What should I do?"
    c "saoirse: She has been a nuisance, but she isn't doing much. So, something mild would be enough."
    c "A.I.: Try blackmailing. Who knows what you can dig up on her.."
    c "saoirse: Yes! Precisely what I should do.. Thank you."
    c "saoirse: Thank you, friend!"

    scene black

    "DAY 44: MONDAY"

    "AFTER SCHOOL HOLIDAY BREAK"

    scene bg school entrance

    # add sfx school bell ringing

    f "(Back to school..)"

    s "Good morning, Fevronia!"

    show saoirse smilesweetly

    f "(Suspicious..)"

    f "Good morning, president."

    s "Fev, I have something very important to tell you. We should head to the student council."

    show saoirse omnimoussmile

    f "I understand.."

    f "(This is so strange.. Why is she being so friendly now?)"

    f "(I don't think she has any malicious intent however. Let's just see how this ends.)"

    scene black

    scene bg classroom

    s "You know, lately I've been starting to be more aware of my behavior."
    s "So, I'm sorry if I came out as being too aggresive before."

    show saoirse frown

    f "(A sudden apology?)"

    s "But.. I need to induce harsher measures now.."
    f "What do you mean by that?"

    s "Fevronia, I am very well aware you're an orphan, currently lodging with your neglectful aunt."
    s "You really don't have much of anyone in your life.."

    show saoirse omnimoussmile

    s "You're alone.. very alone.."
    s "That's why.. I wanted to say.."
    s "If you pose a threat to me or my 'friend'.."
    s "I'll report your aunt for being an illegal immigrant and have her deported."

    s "Not only that, but I'll spread the articles about your family."
    s "Your father was a real stalker, wasn't he? He died by the very victim he was watching over."
    s "In addition.. your mother, was an asylum patient, drinking away her life as she passed in the very same institute."

    show saoirse ecstasy

    s "It must be a terrible fate to have low-life's like them as your parents, hah?"
    s "It must be more of a horrible fate to live as the child of two mentally unstable people."
    s "Such a black sheep wouldn't deserve to be in a prestigious institute like ours."

    show saoirse smilesweetly

    s "Do you understand? Your brain is very active in situation such as these.."
    s "If you dare.."

    show saoirse actuallycrazy
    s "If you dare do something risky.. this is what will happen to you.."

    f "..."
    f "I understand.."
    f "(...)"
    f "(So that's how you're going to play..)"
    f "(We are more alike than I had previously imagined..)"
    f "(I can't help but want to laugh right now! It really is a fate!)"
    f "(I can't wait for you to keep surprising me.. It's truly exhilarating to be alive!)"
    f "(You.. no, we.. we'll have a table waiting in hell, just for the two of us.)"
    f "(I can't wait.)"

    f "I understand the conditions."
    f "We have a tacit agreement, yes?"

    s "Yes."

    show saoirse unstable
    s "Yes, we do.."

    scene black

    return

label scene_12_good:
    scene black

    f "Saoirse! What are you doing?!"

    s "Fev..?"

    show saoirse unsure

    f "Saoirse.. are you okay?"

    s "No.."
    s "No, no, no!"
    s "That lady.. she's wrong!"

    label choices13:
        menu:
            "What..?":
                $ sanity_level -= 2
                jump choices13_common
            "What are you talking about?!":
                $ sanity_level -= 4
                jump choices13_common
    
    label choices13_common:
        s "You know exactly what I'm talking about!"
    
    s "That lady.. she dared to say something like A.I. could ruin her life?!"
    s "Haha! Utterly ridiculous!"
    s "It's just a machine! A piece of machine used to help people!"

    show saoirse veryunstable

    s "Does she know how ignorant she sounds?!"
    s "There's people.. out there somewhere in this world who's lives benefited of it!"

    s "How many people now have access to express themselves through writing, through art, because of this new innovation!"
    s "How many people now can have access to tools that help them in their day-to-day lives?!"
    s "All because of A.I.!"

    f "..."

    s "You understand, right?"
    s "That without the support, without anyone else to look after you or anything.."
    s "..you're nothing without others!"

    f "Saoirse.."
    f "..is it because of the condition of your hands..?"

    s "(!!!)"

    f "I understand that it's been a very hard few weeks, Saoirse."
    f "When you returned to school, you chose to hide your hands.."
    f "..or cover it with gloves."
    f "You're ashamed of yourself, aren't you?"

    f "You're ashamed that you can't even fulfill the bare minimum of your own expectation.."
    f "But then, why have you gotten so enamored with A.I.?"
    f "Why is it that in the past few weeks, you've become absoerbed within your own bubble, ignoring everything as life passes by?"

    s "You don't understand!"
    s "It's my.."
    s "It's the only thing I have to function.."
    s "..like a normal human being."
    s "That's why.. That's the reason."

    s "I just hate feeling inferior.. I'm sorry.."
    s "I'm sorry..."
    s "I'm sorry I have to burden you with such.. ugly emotions.."
    s "Please, just.."
    s "..please just get away from me."
    s "I'm too much of a miserable wretch.. I can't let you get any closer to me."

    s "Please.. let me be.."

    label choices14:
        menu:
            "Saoirse.. I can't do that..":
                $ sanity_level += 3
                jump choices14_a
            "Okay.. but, will you be okay?":
                $ sanity_level -= 10
                jump choices14_common
    
    label choices14_a:
        f "Saoirse, I understand you're insecure about the condition of your hands."
        f "I understand that you might feel useless without them.."
        f "But, you know.. people like you have long adapted to live life even before A.I."

        s "Really..? I don't believe that.."
        s "People like me.. we are just a burden to society."
        s "..and we remain useless to the ends of our lives--"

        f "--That's not true!"
        f "You're just projecting your own feelings to other people.."

        f "You know, there were people who went through suffering like you."
        f "Frida Kahlo, for example. A painter who was paralyzed from wait down, who lived in excruciating pain every day.."
        f "Yet, she continued to use her hands to paint and create art through it!"
        f "And when she needed her arms to be amputated, she continued to draw with her mouth!"

        f "Then, there was the famous Beethoven, a composer who wrote symphonies and songs!"
        f "He turned deaf in his old age, but he never gave up his passion of music."
        f "He kept findings ways to still compose and create melodies!"

        f "No matter what age, what time, what skill sets or what limitations a person has.."
        f "..they are capable of creating beauty from pain!"
        f "Writers will continue to draft tales from their own tragedies."
        f "Musicians will compose pieces forever more, even if their ears bleed."
        f "..and so should you!"

        show saoirse unsure
        s "..."

        f "That's why.. your hands are not the issue here, Saoirse."
        f "It's just how you process it."
        f "Saoirse, you're much more than being President of the student council.."
        f "You're much more than being an A+ student within this school.."
        f "And of course, you're WAY more than the people you surround yourself with.."

        f "You are a person, no matter how insignificant you might seem among tens, hunderds, thousands.."
        f "..you have people who love you!"
        f "People that'll open the door for you.."
        f "People who say good morning and greet you every day before and after school.."
        f "People who work hard because your presence gives them hope!"

        f "You are enough for the world, Saoirse."
        f "You are enough for people.."
        f "..and maybe, one day.."
        f "..you'll be enough for yourself."

        s "..."

        s "..I don't have much faith for myself.."
        s "..especially in recovering from this."

        s "I.. don't think I can even do anything anymore.."
        s "I don't even know.. what I should do.."
        s "I just.."
        s "..don't want to be alone."

        f "Saoirse.."
        f "I understand."

        f "Our lives aren't perfect, but you have to always try for yourself.."
        f "Cause sometimes, before we save others.."
        f "We must save ourselves first."

        s "Do you really think I can do that?"

        label choices15:
            menu:
                "Of course.":
                    jump scene_13_good
                "I don't know, can you?":
                    jump scene_13_good

    label choices14_common:
        s "..."

        s "..I don't have much faith for myself.."
        s "..especially in recovering from this."

        s "I.. don't think I can even do anything anymore.."
        s "I don't even know.. what I should do.."
        s "I just.."
        s "..don't want to be alone."

        f "Saoirse.."
        f "I understand."

        f "Our lives aren't perfect, but you have to always try for yourself.."
        f "Cause sometimes, before we save others.."
        f "We must save ourselves first."

        s "Do you really think I can do that?"

        label choices16:
            menu:
                "Of course.":
                    jump scene_13_optionC
                "I don't know, can you?":
                    jump scene_13_optionC

label scene_13_good:
    # This is the Good Ending.
    scene black

    scene bg podium
    # add cheerful music
    # add cheerful noises

    s "Good morning, everyone!"
    s "I would like to congratulate everyone for successfully completing a major milestone in your life.."
    s "..graduating!"

    s "I believe everyone has worked quite hard to achieve their goals."
    s "And so.. to keep this announcement short—"

    s "For the entire last week of school, everyone is relinquished of their duties!"
    s "May everyone use the last bit of time left to have fun and spend time with their friends!"

    show saoirse bighappysmile

    f "Saoirse!"
    f "You've done quite well!"

    s "Aww, thank you, Fev! But.."
    s "I was expecting more than 'quite well', you know?"

    f "D-Don't push it!"

    s "Aww, you're shy again!"
    s "It's cute when you act like that."

    show saoirse smug

    f "Moving on.. Saoirse, how have your doctor appointments gone these times?"

    s "Oh, it went well!"
    s "The doctor said my hands are gonna recover in just a few weeks."
    s "My physical therapy session went really well!"

    s "Maybe, perhaps when my hands recover— I'll conquer the world with my writing prowess!"

    f "Heh, maybe.."

    scene black

    f "Maybe you'll do, Saoirse."

    return