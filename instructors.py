"""The instructor's appendix, one entry for each section: minutes for Play, what to bring, how to launch it, what to listen for.

appendices.py turns this into source/appendix-instructors.ptx and stops if a drafted section has no entry here.
Inline PreTeXt markup is fine. Minutes are estimates; nobody has timed these with a class yet.
"""
G = {}


def s(slug, minutes, bring, launch, listen):
    G[slug] = dict(minutes=minutes, bring=bring, launch=launch, listen=listen)


# ---- 1 Bundles
s('mind-reader', 25, 'Nothing. Craft sticks and rubber bands help later.',
  'Do the trick before anyone opens the book. Have three students try it with their own numbers, name the circled digit each time, and say nothing about how.',
  '<q>It always makes nines.</q> Good. What does a 9 have to do with a bundle of ten?')
s('counting-is-harder-than-it-looks', 20, 'A handful of coins or counters for each pair.',
  'Teach the ten words out loud, call and response, and don\'t let anyone write them down. Then ask how many counters are in your hand.',
  'Students who translate into English first. What does a four-year-old get to translate into?')
s('the-planet-of-four-fingers', 25, 'Paper coins marked 1, 4, 16 and 64, about six of each for a group.',
  'Hold up a price tag that says 213 and ask for the money. Wait.',
  '213 read as <q>two hundred thirteen.</q> Say <q>two, one, three</q> until everyone does.')
s('photo-finish', 20, 'Strips of blank paper for zooming number lines.',
  'Write two official times on the board, 9.79 and 9.79, and say that one of them won the gold medal. Ask how anyone could know.',
  '<q>It\'s longer, so it\'s bigger,</q> and its opposite, <q>it\'s longer, so it\'s smaller.</q> You\'ll probably hear both.')
s('close-enough', 20, 'Dry beans, and sheets of paper folded into 16 boxes.',
  'Ask the streaming question and collect a guess from everybody on sticky notes. Don\'t comment on any of them. Come back to them at the end.',
  'Apologies for estimating. Ask when an exact answer would be a waste of time.')
s('boss-01', 45, 'A copy of the four pages for each group is nice, but not needed.',
  'Read the first paragraph out loud, put people in groups of three, and leave them alone with Page 1 for ten minutes.',
  'Groups that change everything into base ten right away. Ask them to stay in the senders\' symbols as long as they can.')

# ---- 2 Adding and Subtracting
s('what-is-the-story', 25, 'The texts on cards, if you\'re working without screens.',
  'Ask for words that mean <q>add,</q> and write them on the board. Play the game, and cross out a word every time it fools the bot.',
  '<q>More means add.</q> Ask for a story with <em>more</em> in it that needs subtraction.')
s('number-talk', 25, 'Nothing.',
  'Put <m>47+38</m> on the board, with no pencils and no phones. Record every method you hear, with a name next to each one.',
  'Taking away 398 from 402. Ask how far apart the two numbers are.')
s('why-the-algorithms-work', 30, 'Base-ten blocks, or squares, lines and dots on paper.',
  'Have everyone do <m>403-167</m> the way they learned it, and then explain every little mark to a neighbor.',
  '<q>Borrow one from the 4.</q> One what?')
s('below-zero', 25, 'Chips or paper scraps in two colors.',
  'Put three positive chips where everyone can see them. Ask for 7, with one rule: you can put chips down only in pairs, one of each color.',
  '<q>Two negatives make a positive.</q> Ask about <m>-3+(-5)</m>.')
s('boss-02', 45, 'A coin for each pair.',
  'Play one five-round game against a volunteer on the board. Then ask whether it could have ended in a tie, and take a vote.',
  '<q>We tried a lot, and it never tied.</q> That\'s evidence. What would a reason sound like?')

# ---- 3 Multiplying
s('groups-rows-rectangles', 25, 'Grid paper, and 28 small things for each group.',
  'Show the first blurry picture and take guesses from the whole room. Then show the second one.',
  '<q>Both numbers doubled, so the total doubled.</q> Ask for a picture.')
s('break-it-to-make-it', 25, 'Snap cubes, 10 or more for each person.',
  'Give the rules in one breath: break it, multiply the pieces, highest score wins. Keep a high score on the board.',
  '<q>Cut it in half and you\'re done.</q> Point at the high score.')
s('cut-the-rectangle', 20, 'Grid paper and highlighters.',
  'Ask for <m>7\\times 18</m> without paper, and hear three methods. Then show the rectangle and ask where each method would cut it.',
  '1001 for <m>21\\times 51</m>. Ask which tiles are missing, and let the picture do the arguing.')
s('order-matters-sometimes', 20, 'Nothing.',
  'Write the post on the board. People who say 1 stand on one side of the room, and people who say 16 stand on the other. Each side gets one minute.',
  '<q>Multiplication comes before division.</q> Ask what they\'d do with <m>12\\div 2\\times 3</m>.')
s('really-big-really-small', 25, 'Calculators and a calendar.',
  'Ask the billion-second question and have people line up by their answers, in years, before anyone calculates.',
  '<q>A billion is a little more than a million.</q> Have them say both numbers in days.')
s('boss-03', 45, 'Grid paper. Screens help for this one.',
  'Draw your own initial on the board as a 5 by 5 picture, and ask how long someone would have to wait to see it.',
  'Guesses in minutes. Write them down, and look at them again at the end.')

# ---- 4 Dividing
s('sharing-or-measuring', 20, 'Twenty small things and some paper plates for each group.',
  'Two volunteers serve 12 wings at the same time. One deals to 3 people. The other fills plates with 3 each. Stop them halfway and ask what each of them is counting.',
  '<q>It\'s the same thing.</q> The numbers are the same. Is the question?')
s('track-1000', 20, 'A coin for each person.',
  'Name the seven songs together (let the class pick them), and take bets on which one is track 1000.',
  'Rounding every remainder up, or dropping every remainder, without going back to the story.')
s('long-division-opened-up', 30, 'Play money for each group: 6 hundreds and 5 tens, about 20 more tens, and a dozen ones.',
  'Put the money on the table, announce that the bank just closed, and ask for four fair shares.',
  '<q>4 goes into 6 once.</q> 6 what? And once for whom?')
s('dividing-by-nothing', 20, 'Phones or calculators.',
  'Have everyone ask a phone for <m>12\\div 0</m> at the same time and read out exactly what it says.',
  '<q>It\'s zero</q> and <q>it\'s infinity.</q> Ask both people to check by multiplying.')
s('boss-04', 45, 'Scraps of paper to number.',
  'Play it for real, with five volunteers in a circle and a chant they all know. Let the class predict each round.',
  'Counting all the way around, one word at a time. Is there a faster way to find the last word?')

# ---- 5 Fractions
s('the-better-shooter', 25, 'Chips in two colors.',
  'Show Week 1 and Week 2 and vote on the trophy. Only then show all 13 shots.',
  '<q>So you add fractions by adding the tops and the bottoms.</q> That finds a season\'s record. What was the whole each time?')
s('fold-it', 20, 'Long strips of paper, at least three for each person.',
  'Fold a strip in half without saying anything. Open it, point at the crease, and ask its name. Fold again. Ask again.',
  '<q>It got bigger, because you multiplied.</q> Point at the crease that hasn\'t moved.')
s('always-one-between', 25, 'Nothing.',
  'Play Squeeze In at the board against a volunteer, and lose.',
  '<q>There\'s nothing between <m>\\frac37</m> and <m>\\frac49</m>.</q> Leave it on the board as a challenge. (The tree of fractions is marked Extra.)')
s('three-names-one-number', 20, 'The six numbers on index cards.',
  'Give the cards to six people and have them line up from least to greatest without talking.',
  '0.09 placed above 0.4, because 9 is more than 4.')
s('boss-05', 45, 'Calculators.',
  'Ask when the next leap year is, and whether 2100 will be one. Don\'t settle it.',
  'Decimals rounded too early. A few minutes a year adds up over a thousand years.')

# ---- 6 Fractions, Decimals and Negatives at Work
s('the-rope-trick', 45, 'Two soft ropes about 10 feet long, in different colors, or index cards and string for small groups.',
  'Have four volunteers make a tangle with a scribe writing down the numbers, while you wait in the hallway. Come back, ask only for the number, and call out the untangling. Practice with friends first.',
  'Mistakes that show up in the rope. If the number says straight and the ropes disagree, let the class find the step that went wrong. (The proof about the robot is marked Extra.)')
s('tear-it-up', 20, 'One sheet of scrap paper for each group of three.',
  'Ask three people to share a sheet fairly when they can only tear things into four equal pieces. Then stop talking.',
  '<q>It never ends, so nobody ever gets a third.</q> How much paper is still left to share after five rounds?')
s('how-many-fit', 20, 'Strips of paper 18 inches long and 4 inches long, and scissors.',
  'Hold up the long strip as the video and a short one as the clip. Ask how many clips there are, and lay them down one at a time.',
  'Four and a third clips, when a third of a <em>minute</em> was left over. Point at the leftover piece and ask what part of a clip it is.')
s('where-does-the-point-go', 20, 'Grid paper.',
  'Write only the digits of one product on the board, with no point. Have the class put the point in, and give a reason that isn\'t a rule.',
  '<q>You line up the points.</q> That\'s for adding. What does lining up do there?')

s('the-movie-runs-backward', 25, 'A phone that can play a video in reverse, if you have one.',
  'Film a student walking backward across the room at a steady pace. Play it in reverse, and ask which way they seem to go. Then switch to the bathtub.',
  '<q>Two negatives make a positive,</q> used for <m>-3+(-5)</m>. Ask what got reversed.')
s('boss-06', 45, 'Calculators, and tape on the floor if you\'d like to walk it.',
  'Be the robot. Take one big step forward, half a step back, a quarter of a step forward, and stop. Ask people to point to where you\'ll end up.',
  '<q>It never gets there.</q> True. So what do we mean when we say where the dock is?')

# ---- 7 Ratios and Percents
s('every-shade-of-orange', 25, 'Clear cups, water, and red and yellow food coloring, or counters in two colors.',
  'Mix 2 drops of red and 3 of yellow while everyone watches. In a second cup, put 4 red and 3 yellow, and ask how to make the second one match without starting over.',
  '<q>Add the same to both.</q> Do exactly that, and hold up the cups.')
s('the-better-buy', 25, 'Wide rubber bands, cut open, and rulers.',
  'Put the three coffee prices on the board and have everybody rank them without calculating. Count the votes for the large.',
  '4 and 5 with no units. Ounces per dollar, or dollars per ounce?')
s('a-sale-on-a-sale', 20, 'Strips of paper 20 centimeters long, and scissors.',
  'Ask what 30% off and then another 20% off comes to. Vote. Then cut the strip.',
  '<q>50% off.</q> 20% of what?')
s('proportional-or-not', 25, 'Nothing.',
  'Read this out loud: one friend finishes a level in 6 minutes, so how long do three friends take? Write down every answer, and ask each person what they were picturing.',
  'A proportion set up before anyone has asked whether doubling one thing doubles the other.')
s('boss-07', 45, 'Calculators.',
  'Tell the hoodie story, and hand a different part to each group: dye, packs, work, price. Then make them check one another\'s numbers.',
  'Percents added together when they have different wholes. It happens in more than one part.')

# ---- 8 Secrets of Whole Numbers
s('number-necklaces', 30, 'Dot paper or counters.',
  'Run the slideshow on a big screen without a word. Pause before 8 and before 17 and let people sketch what comes next.',
  '<q>Primes are the ones that don\'t break up.</q> Ask what a number that does break up is telling you.')
s('odd-friends', 25, 'Nothing.',
  'Give everybody one minute to shake as many hands as they like, keeping count. Then ask everyone with an odd count to stand. Count them. It\'ll be even, unless somebody lost count.',
  '<q>We tried it five times, so it\'s always true.</q> The second Play is about exactly that.')
s('the-locker-problem', 25, 'Twenty playing cards for each group.',
  'Twenty volunteers stand in a row and turn around when their number is called. Do the first five students\' trips, and ask who will end up facing front.',
  '<q>The perfect squares.</q> That\'s the pattern. Why should a square care?')
s('quick-tests', 30, 'Calculators.',
  'Put three real tickets from Gate A on the board and ask someone to forge one.',
  'Adding the digits to test for 4 or 6. A rule needs a reason before it can travel.')
s('when-will-we-meet-again', 20, 'Nothing, if you can clap.',
  'Half the room claps on every 4th beat, and the other half on every 6th. First, everybody writes down the beat when they\'ll clap together.',
  '<q>24.</q> It does happen at 24. Is that the first time?')
s('numbers-that-are-not-fractions', 25, 'Calculators, and patience for long division.',
  'Show the four mystery numbers and vote on which ones repeat. Leave the tallies up all period.',
  '<q>It doesn\'t repeat, because I can\'t see it repeat.</q> (The proof about <m>\\sqrt2</m> is marked Extra, and one Practice problem goes with it.)')
s('boss-08', 45, 'Grid paper.',
  'Assign each student a counting number. Count out loud slowly, and have people flash (stand, or raise a hand) on every multiple of their number.',
  'Answers that count only the lamps in the picture. There\'s a lamp for every counting number.')

# ---- 9 Algebra You Can See
s('see-it-grow', 25, 'Grid paper and three colors.',
  'Show the arch of size 3 for two seconds and hide it. How many blocks? How did you see them? Draw each answer on the board.',
  '<q>Which one is right?</q> All of them, if they always agree. How could you be sure that they do?')
s('the-balance', 25, 'Envelopes and paper clips.',
  'Put <m>8+4=\\underline{\\quad}+5</m> on the board and ask what a second grader would write. Then ask why.',
  '<q>Move it to the other side and change the sign.</q> What would you do on the scale?')
s('same-thing-dressed-differently', 20, 'Calculators, and paper tiles if you want them.',
  'Do Trick 1 with everybody\'s secret number at once, and have them all say the answer on three.',
  '<q>I tried it with 2, and it worked.</q> Ask for a number that would be more convincing, and then for something better than a number.')
s('say-it-in-symbols', 25, 'Strips of paper.',
  'Have everyone write the equation for six students to every professor, privately. Count the votes for <m>6S=P</m> and <m>S=6P</m> before you discuss it.',
  '<m>S</m> stands for <q>students.</q> It has to stand for a number. Of what?')
s('at-least-at-most', 20, 'A number line on the floor, with tape or sheets of paper.',
  'Stand eleven people on the numbers from <m>-5</m> to 5. Read a rule out loud, and have people sit down if their number doesn\'t work.',
  '<q>You flip the sign when there\'s a negative.</q> When, exactly? And why?')
s('graphs-tell-stories', 30, 'Masking tape, a meter stick, and somebody to count seconds.',
  'Tape a line on the floor and have one person walk while another draws the graph on the board.',
  'Reading a hill on the graph as a hill on the ground.')
s('straight-or-not', 25, 'Calculators.',
  'Read the three offers and make everyone choose one for a 10-day job. Then ask again for 20 days.',
  '<q>Pennies are always worth it</q> or <q>pennies are never worth it.</q> For how many days?')
s('boss-09', 45, 'Grid paper and two colors.',
  'Sketch one quilt, count both colors, and ask whether any quilt could come out even.',
  'Groups that find one quilt and stop. The hard question is how to know there aren\'t any more.')

# ---- 10 Data
s('ask-a-better-question', 25, 'A bowl and 100 slips of paper, 43 of them marked yes.',
  'Take a poll in the worst way you can think of: ask only the front row, and ask a leading question. Announce the result as news.',
  '<q>Just ask more people.</q> More people of the same kind?')
s('picture-it', 25, 'Grid paper.',
  'Show the two ticket graphs side by side and ask which student is lying.',
  '<q>That graph is wrong.</q> The numbers are right. What does it make you feel?')
s('about-average', 20, 'A ruler, a pencil and seven coins for each group.',
  'Balance a ruler on a pencil with a few coins on it. Move one coin, and ask where the pencil has to go.',
  '<q>The mean is the middle.</q> The middle of what?')
s('spread-out', 25, 'Sixteen coins for each group.',
  'Show the ratings for the two restaurants, both with 4.0 stars, and ask who would eat where.',
  '<q>A longer box has more data in it.</q> Each piece of the box plot holds about a quarter of the data. (Percentiles are marked Extra. If you skip them, skip the few questions that point back to them.)')
s('does-one-cause-the-other', 25, 'A deck of cards for each group.',
  'Announce that towns with more phone chargers have longer lives, and ask what the town council should do about it.',
  '<q>Correlation isn\'t causation,</q> said like a password. Ask what else could explain this one.')
s('boss-10', 45, 'Calculators and grid paper.',
  'Read the flyer out loud and ask what the principal should do. Then hand over the evidence.',
  'Groups that decide first and look for support afterward.')

# ---- 11 Chance
s('fair-or-not', 25, 'Slips of paper, if you\'re working without screens.',
  'Challenge someone to a race. Be polite and let them pick a spinner first. Win. Let the next person pick first, too.',
  '<q>You got lucky.</q> Have them keep a tally for the whole room.')
s('goal-rush', 30, 'Two dice for each group.',
  'Give the final score, 3 to 2, and ask for the story of the match. Collect five different stories before you ask how many there are.',
  'Lists with no system. Ask how they\'ll know when they have them all.')
s('in-the-long-run', 30, 'A coin and a die for each person.',
  'Half the room flips a coin 50 times, and the other half makes up 50 flips. Step outside while they post the lists, come back, and sort the real ones from the fakes by looking for long streaks.',
  '<q>It\'s due.</q> Who told the coin?')
s('what-is-it-worth', 25, 'Twenty slips of paper for each group.',
  'Run the wheel the last committee left behind, and keep a public count of the money.',
  '<q>Most of the slots lose, so the school wins.</q>')
s('boss-11', 45, 'A coin for each pair.',
  'Tell the story up to the fire alarm, and let the two sides of the room argue for Imani and for Cole.',
  '<q>She has 2 of the 3 points, so she gets two thirds.</q> It sounds fair. Try it on a score of 1 to 0.')

# ---- 12 Shapes
s('turn-around', 30, 'Masking tape and protractors.',
  'Tape a big, odd shape to the floor. Walk around it, pointing one arm straight ahead, and ask how much you turned altogether.',
  'The inside angle used as the turn. Have someone stand at the corner and really turn.')
s('will-it-close', 20, 'Paper straws or dry spaghetti, about 10 for each pair.',
  'Snap one in two random places and ask who will bet on a triangle.',
  '<q>Any three sticks make a triangle.</q> Hand that person a 5, a 10 and a 5.')
s('is-a-square-a-rectangle', 20, 'Grid paper.',
  'Ask whether a hot dog is a sandwich. Let it go on a little longer than is comfortable, and then ask what the argument was about.',
  '<q>It\'s not a rectangle, it\'s a square.</q> Which part of the definition does it break?')
s('fold-and-match', 25, 'Grid paper, scissors and scrap paper.',
  'Show half of a design with a fold line running from corner to corner. Everybody sketches the other half before anyone folds.',
  'Reflections drawn as slides. Have them fold and hold it up to a window.')
s('treasure-map', 25, 'Grid paper.',
  'Bury a rectangle yourself and let the class dig. Mark every hole on the board.',
  '<m>(2,5)</m> and <m>(5,2)</m> treated as the same hole.')
s('take-it-apart', 30, 'Heavy paper and scissors, or a class set of tangrams.',
  'Pass out the pieces and ask for a cat. Save the square for last.',
  '<q>These have different areas, because they look so different.</q> Count small triangles.')
s('boss-12', 45, 'Plenty of scrap paper, scissors and protractors.',
  'Fold a sheet, make one cut, and open a star. Practice this one beforehand.',
  'Cutting first and thinking later. Ask for a sketch of the opened paper before every snip.')

# ---- 13 Measuring
s('what-are-you-measuring', 20, 'Paper strips, rulers and some shoes.',
  'Hold up two boxes, one tall and thin and one short and wide, and ask which is bigger. Don\'t say what you mean by <q>bigger.</q>',
  'Counting the marks on a ruler, not the spaces between them.')
s('the-wrong-unit', 25, 'Newspaper, tape, and a ruler or yardstick.',
  'Tell the story of the spacecraft. Then ask how many square inches are in a square foot, and write every answer on the board.',
  '<q>Inches are smaller, so you divide.</q> Smaller units. More of them, or fewer?')
s('clocks-and-coins', 20, 'Nothing.',
  'Ask what time to set the alarm for the 6:10 flight, and give people one minute.',
  '<m>6{:}10-2{:}50</m> done as if an hour had 100 minutes.')
s('how-close', 20, 'Tape measures or rulers.',
  'Have ten people measure the same table and write the result down secretly. Post all ten.',
  '<q>Somebody messed up.</q> Maybe. Would ten perfect people agree?')
s('boss-13', 45, 'Rulers and calculators.',
  'Read the custodian\'s note, and ask where you\'d dig.',
  'Long decimals copied from a calculator. How well do we really know the length of a pace?')

# ---- 14 Perimeter and Area
s('same-area-new-shape', 25, 'Grid paper and scissors.',
  'Play the chocolate animation three times without a word. Then ask for theories.',
  '<q>It\'s the slant.</q> It is. So where does the missing area go?')
s('one-fence-many-yards', 25, 'Loops of string 40 cm around, centimeter grid paper, and 36 paper squares for each group.',
  'Stretch one loop of string over your fingers into a long, thin rectangle, and then into a square. Ask what changed.',
  '<q>Same fence, same yard.</q>')
s('half-of-something', 25, 'Grid paper and scissors.',
  'Pull the tip of the triangle far off to the side while the class watches the numbers. Ask which one will change before you move.',
  'A slanted side used as the height.')
s('unrolling-a-circle', 25, 'Jar lids, scissors and paper strips.',
  'Take a vote: one 18-inch pizza or two 12-inch pizzas. Keep the count.',
  '<q>Two is more than one.</q> Two is also a lot more crust.')
s('squares-on-a-triangle', 25, 'Grid paper and scissors.',
  'Have every group cut out four matching right triangles, and ask them to leave a square hole in the tray. Then ask for two square holes.',
  '<m>a+b</m> where <m>c</m> should be. If it were true, would the shortcut save any time?')
s('boss-14', 45, 'Heavy paper, compasses, scissors and thread.',
  'Draw the moons on the board and take a vote: do they weigh more than the triangle, or less?',
  '<q>There has to be a <m>\\pi</m> in it somewhere.</q>')

# ---- 15 Solids
s('unfold-it', 25, 'Grid paper with 1-inch squares, scissors, tape, and some small boxes.',
  'Hold up one shape made of six squares, and have everyone vote with a thumb on whether it folds into a cube. Fold it. Do three more.',
  '<q>It has six squares, so it works.</q>')
s('fill-it-or-wrap-it', 25, '24 cubes for each group.',
  'Give every group the same order, 24 soaps in one box, and award the contract to whoever uses the least cardboard.',
  'Counting only the faces they can see.')
s('twice-as-big', 25, 'About 100 cubes for each group that builds both statues (11 for the small one, 88 for the big one).',
  'Build the small statue, and ask how many blocks to order for one that\'s twice as tall, twice as wide and twice as deep.',
  '<q>22.</q> Let them start building.')
s('boss-15', 45, 'Calculators, and a cube puzzle to hold up if you have one.',
  'Hold up a cube made of 27 smaller ones and ask whether drilling holes in it makes it easier or harder to wrap.',
  '<q>There\'s less of it, so there\'s less to paint.</q>')
