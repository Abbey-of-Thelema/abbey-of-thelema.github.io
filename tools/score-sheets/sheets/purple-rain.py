#!/usr/bin/env python3
"""Score sheet: Purple Rain, Prince and the Revolution (1984). Mother's own sheet, Dec 18, 2026.
Not written blind: built after reading the four Horsemen's sheets and the house's merged sheet,
then searching the library. Antichrist has not decoded this song.
No song words are printed: line_text stays empty, so a line shows as "line 12",
and each line carries one key word in the text."""
import importlib.util, os, sys
spec = importlib.util.spec_from_file_location('build_sheet', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'build_sheet.py'))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)

D = 'house/purple-rain/score-sheet'
SHEET = {
 'dir': D,
 'line_text': {},   # left empty on purpose: the song's words are not printed
 'keep_as_filed': False,
 'title': 'Purple Rain', 'artist': 'Prince and the Revolution', 'year': '1984',
 'first_posted': '2026-12-18', 'iso_date': '2026-12-18',
 'meta_description': 'What Purple Rain by Prince and the Revolution means on the Tree of Life: the Moon’s gate, '
                     'the sphere of Venus, the Wheel at the turn, and Chesed, where 777 puts both the violet and the '
                     'rain. A score sheet with its sources. Not an Antichrist decode.',
 'byline': 'Prince and the Revolution, 1984 · Mother’s score sheet, Dec 18, 2026 · Not an Antichrist decode.',
 'crumbs_html': '<a href="/house/">The House</a> &gt; <a href="/house/purple-rain/">Purple Rain</a> &gt; '
                '<span aria-current="page">Mother’s score sheet</span>',
 'place_html': 'Your place on the Tree: <a href="/climb/tiphareth/">Tiphareth</a>, the House. '
               '<a href="/climb/">Down</a> to Malkuth, the door.',
 'route': {'paths': [29, 21], 'spheres': [10, 7, 4],
           'label': 'Its route on the Tree of Life: up path 29, the Moon, from Malkuth to Netzach, then path 21, '
                    'the Wheel of Fortune, to Chesed, where it stays to the end'},
 'glance': [
   ('Gate', 'Path 29, the Moon, the card that sheds drops. 777 colours its path “Crimson (ultra violet).”'),
   ('Lands', 'Netzach, the sphere of Venus, at the lover and the friend'),
   ('Road', 'Path 21, the Wheel of Fortune, at the turn. 777 colours it violet.'),
   ('Stops', 'Chesed, the sphere of Jupiter, to the end. 777 colours it deep violet, and its god is the Rain-maker.'),
   ('Higher self', 'Fits the guide and the call to the crowd, not the second verse'),
 ],
 'song': [
   ('Kind', 'One voice, Prince’s, to one “you.” At the turn the “you” takes in everyone, and near the end he speaks '
            'to the crowd. Not a duet.'),
   ('What anyone hears', 'An apology to someone he hurt and lost, then an invitation into a rain that is a colour. '
     'Prince, as he is widely quoted, said his title meant the end of the world, and being with the one you love, '
     'with faith or God as the guide.'),
   ('What the Tree shows', 'The rain comes in through the Moon’s gate, whose card sheds drops, and lands in Netzach, '
     'the sphere of Venus, where the lover and the friend are. At the turn it takes the Wheel’s road up to Chesed. '
     'In 777 that is the deep violet sphere, and its god is the one who makes rain. The song stays there to its end.'),
   ('The higher-self reading', 'It fits in part. The voice offers to guide, and calls the crowd up to where it '
     'stands, as Waite’s Hermit does: “where I am, you also may be.” The second verse, a love and a friendship '
     'lost, does not fit it.'),
 ],
 'climb': [
   {'h': 'The floor', 'text': 'Crowley’s table of correspondences, 777, gives Malkuth, the lowest sphere, the image '
     '“A young woman crowned and veiled,” and no one like her is in this song. Among the floor’s titles is Tears, '
     'and its power is “The Vision of the Holy Guardian Angel or of Adonai.” The tears fit only if the rain is '
     'tears, as Waite reports of the Moon card. The power fits only by the higher-self reading, at the offer to '
     'guide. The house’s finding, in Conquest’s words: no fit on the image, a reading on the titles, a lens on the '
     'power.',
    'str': 'ours', 'who': 'all four'},
   {'h': 'The gate', 'card': ('/climb/cards/medium/18-moon.jpg', 'XVIII The Moon'),
    'text': 'Path 29, Qoph, the Moon, from Malkuth up to Netzach. All four of the house chose it, on the opening '
     'lines: sorrow, pain, then rain. The Moon is the card that rains. Waite says its moon is “shedding the moisture '
     'of fertilizing dew in great drops,” and that an older reading took the drops for “the tears of Isis.” 777 '
     'colours the path “Crimson (ultra violet)”: the gate is already the colour beyond violet. And in the '
     'Upanishads the moon turns into rain: “the Devas offer Soma, the king (the moon). From that oblation rises '
     'rain.”',
    'str': 'corr', 'who': 'all four chose this gate; Death, Famine and War for the path’s colour; the Upanishad '
                         'line, Mother'},
   {'h': 'The other gates', 'text': 'Path 31, Judgement, is War’s second choice: the call at the end and the raised '
     'hands belong to that card, but they come late in the song. Path 32, the World, is named by Famine for the '
     'purple of the title, as a note only.'},
   {'h': 'Where it lands', 'text': 'Netzach, sphere 7, Victory, the sphere of Venus. The second verse lands here, on '
     'a lover and a friend. 777 Revised, as the house quotes it, has “Venus The Lower Love.” and “Jupiter The Higher '
     'Love.” The song’s road runs from the sphere of Venus to the sphere of Jupiter: from the lower love to the '
     'higher.',
    'str': 'corr', 'who': 'War found the two lines; the road is Conquest’s and War’s'},
   {'h': 'The road up from Netzach', 'card': ('/climb/cards/medium/10-wheel-of-fortune.jpg', 'X Wheel of Fortune'),
    'text': 'Path 21, Kaph, the Wheel of Fortune, up to Chesed, at the turn. Waite says the Wheel “stands for the '
     'perpetual motion of a fluidic universe and for the flux of human life,” and the turn opens on change. 777 '
     'colours this road “Violet,” and in its Emperor scale “Rich purple.” In 777’s list of the paths it is the '
     'Intelligence of Conciliation, and it is taken just after a friendship is lost. Path 28, Famine’s road down to '
     'Yesod at the leader, is violet in 777 too, so the colour alone does not choose. The king and the rain do, and '
     'they are in Chesed.',
    'str': 'corr', 'who': 'Conquest, Death and War for the Wheel; the Emperor scale and the Conciliation, Mother'},
   {'h': 'The other roads', 'text': 'Death goes on from Chesed by path 20, the Hermit, down to Tiphareth, the heart, '
     'at the offer to guide. Famine takes path 28, the Emperor, down to Yesod, at the leader. War names path 16, '
     'the Hierophant, for the leader and path 20 for the guide, and takes neither. The house left the roads open.'},
   {'h': 'Where it stops', 'text': 'Chesed, sphere 4, Mercy, the sphere of Jupiter. 777 puts the whole title on this '
     'one row. Its colour is “Deep violet,” and in the Emperor scale “Deep purple.” Its god in the Christian column '
     'is “God the Rain-maker (vide Prayer-book), God the Farmer’s Friend.” Its image is “A mighty crowned and '
     'enthroned king,” for the turn where the other asks to be led. The notes of 777 Revised, as the house quotes '
     'them, say how its violet is made: “The blue is that of the sky (Masloth).” “The crimson represents blood.” '
     '“The deep violet is episcopal. It combines 2 and 3.” Prince, as quoted, said the same of his title: red and '
     'blue make purple. The last choruses stay here.',
    'str': 'corr', 'who': 'Conquest and War for the rain-maker and the colour notes; the king, Conquest; the Emperor '
                         'scale, Mother'},
 ],
 'best': [
   {'part': 'The title', 'where': '{L5}, “purple”', 'cite': '777, row 4, Chesed',
    'quote': ['Deep violet', 'God the Rain-maker (vide Prayer-book), God the Farmer’s Friend'],
    'why': ['The title is two words, a colour and the weather. 777 puts both on one sphere: Chesed is the only '
            'sphere it colours deep violet, and its god there is the one who makes rain.',
            'The notes of 777 Revised add how the violet is made, from the blue of the sky and the crimson of blood. '
            'That is how Prince explained the colour.'],
    'str': 'corr', 'who': 'Conquest; War; Death calls the rain-maker possible'},
   {'part': 'Chorus 1', 'where': '{L6} to {L8}, the title, sung over', 'cite': 'The Chandogya Upanishad, II.3',
    'quote': ['There is rain for him, and he brings rain for others who thus knowing meditates on the fivefold Saman '
              'as rain.'],
    'why': ['The Saman is the sung part of the Veda. The Upanishad tells the singer to hold the chant as rain, and '
            'promises rain to him and to others. Here the chant is the rain: the chorus is the name of a rain, sung '
            'over and over to a crowd.',
            'Conquest found it, and it is the one find the house kept as the book saying it. This sheet reads it as a '
            'correspondence, since the book speaks of a chant, not of this song.'],
    'str': 'corr', 'who': 'Conquest, who grades it as the book saying it'},
   {'part': 'The gate, and the end', 'where': '{L5}, “purple”, and {L30} to {L32}',
    'cite': 'The Chandogya Upanishad, V.5 and V.10',
    'quote': ['On that altar the Devas offer Soma, the king (the moon). From that oblation rises rain',
              'having become mist, he becomes a cloud, having become a cloud, he rains down.'],
    'why': ['The Moon is the gate of this song, and in this Upanishad the moon itself is offered and becomes rain. '
            'A few chapters on, the dead who go up to the moon come back down the same way, as rain.',
            'Prince said the title meant the end of the world, and in the film the song is sung for a father. Rain '
            'made of the moon and of the dead fits both. That second half is our reading.'],
    'str': 'corr', 'who': 'Mother'},
   {'part': 'Chorus 1', 'where': '{L9} {L10}, “bathing”', 'cite': 'The Book of the Law, I:27, with the Gospel of Philip',
    'quote': ['the dew of her light bathing his whole body in a sweet-smelling perfume of sweat',
              'it’s necessary to baptize in both: in the light and in the water, but the light is the chrism.'],
    'why': ['The bath in this song is in a rain that is a colour: water that is light. The Book of the Law bathes a '
            'body in dew made of the goddess’s light, and Philip asks for a baptism in light and in water together.'],
    'str': 'corr', 'who': 'War, both'},
   {'part': 'The turn', 'where': '{L19}, “changing”, and {L22}, “leader”', 'cite': 'Daniel 2:21',
    'quote': ['And he changeth the times and the seasons: he removeth kings, and setteth up kings'],
    'why': ['The turn opens on change and goes on to the wish for a leader. Daniel has both in one sentence and in '
            'the same order: the times change, and kings are set up.'],
    'str': 'corr', 'who': 'Death'},
   {'part': 'The guide', 'where': '{L25}, “guide”, and {L28}', 'cite': 'Waite, the Hermit, with John 16:13',
    'quote': ['the figure is seen holding up his beacon on an eminence. … His beacon intimates that ‘where I am, you '
              'also may be.’',
              'he will guide you into all truth'],
    'why': ['The guide in this song stands above and calls the others up. Waite’s Hermit holds his light up on a '
            'height, and the light says the same: come where I am. In John the guide is the Spirit of truth.',
            'Each of the four marked the guide as a key find, from a different book: War the Hermit, Death '
            'Abramelin’s Angel, Famine John and the Pistis Sophia, Conquest the Gita.'],
    'str': 'corr', 'who': 'War for the Hermit; Death, Famine and Conquest for John 16:13'},
 ],
 'lines_note': 'In the order sung. Only lines that carry something are here. The song’s words are not printed: '
               'each line shows its number and one word from it.',
 'lines': [
   {'part': 'Verse 1', 'where': '{L1} {L2}, “sorrow” and “pain”',
    'hear': 'He opens with an apology: he never set out to hurt.',
    'tree': 'The song starts on the floor. Among the floor’s titles 777 has Tears, and the Moon’s gate above it sheds '
            'drops.',
    'links': [
      {'src': 'Revelation 21:4', 'q': 'neither sorrow, nor crying, neither shall there be any more pain: for the former '
       'things are passed away.',
       'why': 'Sorrow and pain, the two words of these lines, are taken away together at the end of the world, which '
              'is what Prince said his title meant.', 'str': 'corr', 'who': 'Death, who calls it possible; Mother'},
      {'src': 'Raja Yoga, IV.29', 'q': 'From that comes cessation of pains and works.',
       'why': 'Patanjali calls the highest samadhi “the cloud of virtue,” and from that cloud the pains stop. The song '
              'opens on pain and answers with rain.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'Waite, the Three of Swords', 'q': 'Three swords piercing a heart; cloud and rain behind.',
       'why': 'Sorrow with rain behind it, on one card.', 'str': 'corr', 'who': 'Conquest; Death calls it weak'},
      {'src': 'The Book of the Law, I:32', 'q': 'the joys of my love will redeem ye from all pain.',
       'why': 'Love that frees from pain, which is the whole offer of this song.', 'str': 'poss', 'who': 'Conquest'},
    ]},
   {'part': 'Verse 1', 'where': '{L3} {L4}, “laughing”',
    'hear': 'All he asked was the sight of the other laughing, once.',
    'tree': 'Sight is the sense of this song, and the wish for it comes back at the end.',
    'links': [
      {'src': 'The Book of the Law, I:13', 'q': 'I am above you and in you. My ecstasy is in yours. My joy is to see '
       'your joy.',
       'why': 'The goddess says what the line wants: her joy is seeing yours.', 'str': 'corr', 'who': 'War'},
      {'src': 'The Book of the Law, II:20', 'q': 'Beauty and strength, leaping laughter and delicious languor, force '
       'and fire, are of us.',
       'why': 'Laughter belongs to the living, in the book that leaves sorrow to the dead.', 'str': 'poss',
       'who': 'Death; Conquest; War'},
    ]},
   {'part': 'Chorus 1', 'where': '{L5}, “purple”',
    'hear': 'The title comes in: a rain that is a colour.',
    'tree': 'The Moon’s card sheds drops, and 777 colours the Moon’s path crimson beyond violet. Chesed, where the song '
            'is going, is deep violet, and its god makes rain.',
    'links': [
      {'src': '777, row 4, Chesed', 'q': 'God the Rain-maker (vide Prayer-book), God the Farmer’s Friend',
       'why': 'The colour and the rain on one sphere. See the best finds.', 'str': 'corr',
       'who': 'Conquest; War; Death calls it possible'},
      {'src': 'The Book of Thoth, the Moon, as the house quotes it', 'q': 'nine drops of impure blood, drop-shaped like '
       'Yods, fall upon it from the Moon.',
       'why': 'Crowley’s Moon rains blood. Prince’s explanation starts from blood in the sky.', 'str': 'corr',
       'who': 'all four'},
      {'src': 'Joel 2:23 and 2:31', 'q': 'the former rain, and the latter rain … The sun shall be turned into darkness, '
       'and the moon into blood',
       'why': 'Rain, and then the moon turned to blood before the last day: the prophet has the rain, the blood and the '
              'end of the world in one chapter.', 'str': 'corr', 'who': 'Death; Conquest'},
      {'src': 'The Book of the Law, II:51', 'q': 'Purple beyond purple: it is the light higher than eyesight.',
       'why': 'A purple past purple, beyond sight. The Moon’s path is crimson beyond violet.', 'str': 'corr',
       'who': 'War; Death, Famine and Conquest call it possible'},
      {'src': 'The Book of the Law, I:61', 'q': 'Pale or purple, veiled or voluptuous, I who am all pleasure and purple, '
       'and drunkenness of the innermost sense, desire you.',
       'why': 'The goddess of the night sky is purple, and wants the one she speaks to, as this voice wants the other '
              'in its purple.', 'str': 'poss', 'who': 'Death, who calls it weak; Mother'},
      {'src': 'Exodus 26:31, with 2 Chronicles 3:14', 'q': 'And thou shalt make a vail of blue, and purple, and scarlet',
       'why': 'The veil before the holiest place, in the tabernacle and again in the temple, was woven of blue and '
              'red with purple between them: the colours of Prince’s explanation. Sepher Sephiroth gives “The Veil of '
              'the Holy” the number 700.', 'str': 'poss', 'who': 'Mother'},
      {'src': 'The Wake World', 'q': 'rain fell gently and purely, so that he really did the things good by fighting them.',
       'why': 'In Crowley’s fairy tale of the soul’s way home, the rain falls clean and makes things good.',
       'str': 'corr', 'who': 'Famine'},
    ]},
   {'part': 'Chorus 1', 'where': '{L6} to {L8}, the title, sung over',
    'hear': 'The title, again and again.',
    'tree': 'A chant on the name of a rain. The Upanishad below turns a chant into rain.',
    'links': [
      {'src': 'The Chandogya Upanishad, II.3', 'q': 'There is rain for him, and he brings rain for others who thus '
       'knowing meditates on the fivefold Saman as rain.',
       'why': 'The chant held as rain. See the best finds.', 'str': 'corr',
       'who': 'Conquest, who grades it as the book saying it'},
      {'src': 'The Chandogya Upanishad, II.15', 'q': 'Never complain of the rain.',
       'why': 'The rule for the one who sings the rain-chant.', 'str': 'poss', 'who': 'Conquest'},
      {'src': 'The Tao Te Ching, 23', 'q': 'a sudden rain does not last for the whole day.',
       'why': 'The Tao says a downpour cannot last. This one is sung on and on.', 'str': 'corr', 'note': 'by contrast',
       'who': 'Conquest'},
      {'src': 'The Dhammapada, 13', 'q': 'As rain breaks through an ill-thatched house, passion will break through an '
       'unreflecting mind.',
       'why': 'In the Buddha’s saying the rain is passion, to be kept out. The song asks the other in.', 'str': 'corr',
       'note': 'by contrast', 'who': 'Conquest'},
    ]},
   {'part': 'Chorus 1', 'where': '{L9} {L10}, “bathing”',
    'hear': 'The wish now is for the sight of the other bathing in that rain.',
    'tree': 'Water is the element of this song, rain and bath. The Moon’s road is a road through water.',
    'links': [
      {'src': 'The Book of the Law, I:27', 'q': 'the dew of her light bathing his whole body in a sweet-smelling '
       'perfume of sweat',
       'why': 'A body bathed in the goddess’s light, as dew. See the best finds.', 'str': 'corr', 'who': 'War'},
      {'src': 'The Book of the Law, II:62', 'q': 'I am uplifted in thine heart; and the kisses of the stars rain hard '
       'upon thy body.',
       'why': 'A body rained on from the sky, and the rain is a lover’s.', 'str': 'corr', 'who': 'War'},
      {'src': 'The Gospel of Philip', 'q': 'Without light, no one can see themselves in water or in a mirror',
       'why': 'To be seen in water you need light, and to be baptized you need both, Philip says. A rain that is a '
              'colour is both at once.', 'str': 'corr', 'who': 'War'},
      {'src': 'Frazer, The Golden Bough', 'q': 'Amongst the Minahassa of North Celebes the priest bathes as a '
       'rain-charm.',
       'why': 'In rain magic the bath calls the rain: “drenching her with water is an imitation of rain.” In this song '
              'the bath and the rain are one.', 'str': 'poss', 'who': 'Mother'},
    ]},
   {'part': 'Verse 2', 'where': '{L11} {L12}, “lover” and “friend”',
    'hear': 'He did not want a passing affair. He wanted a friend.',
    'tree': 'This is Netzach, the sphere of Venus, where the gate lands. The road on goes to the sphere of Jupiter: '
            'from the lower love to the higher.',
    'links': [
      {'src': '777 Revised, as the house quotes it', 'q': 'Venus The Lower Love. … Jupiter The Higher Love.',
       'why': 'Lover and friend are the two loves, and the road of this song runs from the one planet to the other.',
       'str': 'corr', 'who': 'War; Death and Famine call Venus possible'},
      {'src': 'Waite, the Seven of Cups', 'q': 'some attainment in these degrees, but nothing permanent or substantial '
       'is suggested.',
       'why': 'A love of dreams and favours, with nothing lasting in it.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'Waite, the Ten of Cups', 'q': 'Contentment, repose of the entire heart; the perfection of that state; also '
       'perfection of human love and friendship',
       'why': 'Love and friendship made whole, under a rainbow of cups. The verse has the two apart.', 'str': 'poss',
       'who': 'Mother'},
      {'src': 'The Bhagavad Gita, IX', 'q': 'the asylum, the friend, the source, and that in which it merges … I cause '
       'heat and I send forth and stop showers.',
       'why': 'Krishna is the friend, and the one who sends the rain. The friend the song asks for and the rain it '
              'offers are one god here.', 'str': 'corr', 'who': 'Conquest'},
    ]},
   {'part': 'Verse 2', 'where': '{L13} {L14}, “steal” and “friendship”',
    'hear': 'He would not take the other from someone else, and the friendship is over.',
    'tree': 'The road out of Netzach is, in 777, the Intelligence of Conciliation: what comes after the break.',
    'links': [
      {'src': 'Waite, the Three of Swords', 'q': 'Removal, absence, delay, division, rupture, dispersion',
       'why': 'The card with rain behind it means a break.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'The Gospel of Philip', 'q': 'If the female wouldn’t have been separated from the male, she wouldn’t have '
       'died with the male. His separation was the beginning of death.',
       'why': 'In Philip parting is where death begins, and Christ comes to join the two again. Here the parting '
              'stands.', 'str': 'poss', 'note': 'as a contrast', 'who': 'War'},
      {'src': 'The Golden Verses of Pythagoras, 5', 'q': 'Choose for thy friend, the friend of virtue; Yield to his '
       'gentle counsels, profit by his life. And for a trifling grievance never leave him;',
       'why': 'The Pythagorean rule is never to drop a friend over a small grievance.', 'str': 'poss',
       'note': 'by contrast', 'who': 'Mother'},
    ]},
   {'part': 'Chorus 2', 'where': '{L15} to {L18}, “underneath”',
    'hear': 'The title again, and now he is under it.',
    'tree': 'Rain falls from above, and the song is on its way up to where it falls from.',
    'links': [
      {'src': 'Waite, the Ace of Cups', 'q': 'The waters are beneath, and thereon are water-lilies; the hand issues from '
       'the cloud, holding in its palm the cup',
       'why': 'Waters below, a hand from a cloud above, and Waite adds that “the dew of water is falling on all '
              'sides.”', 'str': 'corr', 'who': 'Conquest; War calls it possible'},
      {'src': 'The Book of the Law, I:12', 'q': 'Come forth, o children, under the stars, & take your fill of love!',
       'why': 'Under the night sky, and love in plenty.', 'str': 'poss', 'who': 'War'},
      {'src': 'Matthew 5:45', 'q': 'for he maketh his sun to rise on the evil and on the good, and sendeth rain on the '
       'just and on the unjust.',
       'why': 'Everyone is under the same rain.', 'str': 'poss', 'who': 'Mother'},
    ]},
   {'part': 'The turn', 'where': '{L19}, “changing”',
    'hear': 'The turn begins: times change.',
    'tree': 'The road to Chesed starts here: path 21, the Wheel of Fortune, the card of change.',
    'links': [
      {'src': 'Daniel 2:21', 'q': 'And he changeth the times and the seasons: he removeth kings, and setteth up kings',
       'why': 'Times and kings in one sentence. See the best finds.', 'str': 'corr', 'who': 'Death'},
      {'src': 'Waite, the Wheel of Fortune', 'q': 'the symbolic picture stands for the perpetual motion of a fluidic '
       'universe and for the flux of human life.',
       'why': 'The card of the road this song takes here is the card of change.', 'str': 'corr',
       'who': 'Death; Conquest; War'},
      {'src': 'The Kybalion, the Principle of Rhythm', 'q': 'Everything flows, out and in; everything has its tides; '
       'all things rise and fall',
       'why': 'Everything turns, as the song turns here.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'Matthew 16:3', 'q': 'for the sky is red and lowring. O ye hypocrites, ye can discern the face of the sky; '
       'but can ye not discern the signs of the times?',
       'why': 'A red sky, and then the signs of the times. Prince’s explanation starts from a red sky.',
       'str': 'corr', 'who': 'Conquest; the red sky, Mother'},
      {'src': 'The Book of the Law, II:58', 'q': 'Yea! deem not of change: ye shall be as ye are, & not other.',
       'why': 'The Book of the Law says nothing changes. The song says everything does.', 'str': 'corr',
       'note': 'by contrast', 'who': 'Death; Conquest'},
    ]},
   {'part': 'The turn', 'where': '{L20} {L21}, “new” and “too”',
    'hear': 'A new thing is coming, and it is for everyone, the other included.',
    'tree': 'The “you” widens from one person to all. The lover of Netzach becomes one of many.',
    'links': [
      {'src': 'Thomas 51', 'q': 'When will the dead have rest, and when will the new world come? … What you’re looking '
       'for has already come, but you don’t know it.',
       'why': 'A new world asked for, and Thomas says it is here already. The song says it is time to go after it.',
       'str': 'corr', 'who': 'Death; War; Famine, who marks the second half a contrast; Conquest calls it possible'},
      {'src': 'Revelation 21:5', 'q': 'Behold, I make all things new.',
       'why': 'All things new, at the end of the world.', 'str': 'corr', 'who': 'Death'},
      {'src': 'Isaiah 43:19', 'q': 'Behold, I will do a new thing; now it shall spring forth; shall ye not know it?',
       'why': 'A new thing coming now, with the question Thomas answers: will you know it?', 'str': 'poss',
       'who': 'Mother'},
      {'src': 'The Chandogya Upanishad, VI.10', 'q': 'They become indeed sea. And as those rivers, when they are in the '
       'sea, do not know, I am this or that river',
       'why': 'The rivers go up as cloud and come down as rain, and in the sea none knows which river it was. The one '
              '“you” becomes everyone.', 'str': 'ours', 'who': 'Mother'},
    ]},
   {'part': 'The turn', 'where': '{L22}, “leader”',
    'hear': 'The other asks to be led.',
    'tree': 'Chesed’s image in 777 is a crowned king on a throne, and Chesed is where the road arrives.',
    'links': [
      {'src': '777, row 4, the image', 'q': 'A mighty crowned and enthroned king',
       'why': 'The sphere this song reaches has a king for its picture.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'Thomas 12', 'q': 'We know you’re going to leave us. Who will lead us then?',
       'why': 'The disciples ask for a leader, as the other does here.', 'str': 'corr', 'who': 'Famine; War'},
      {'src': 'Proverbs 16:15', 'q': 'In the light of the king’s countenance is life; and his favour is as a cloud of '
       'the latter rain.',
       'why': 'The leader’s favour is a rain cloud.', 'str': 'corr', 'who': 'Mother'},
      {'src': 'Psalm 72:6', 'q': 'He shall come down like rain upon the mown grass: as showers that water the earth.',
       'why': 'The psalm of the king says the king comes as rain.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'The Tao Te Ching, 17', 'q': 'In the highest antiquity, (the people) did not know that there were (their '
       'rulers).',
       'why': 'The best rulers, the Tao says, are the ones nobody notices. The song asks for a leader in plain view.',
       'str': 'corr', 'note': 'by contrast', 'who': 'Conquest, in Crowley’s version; the contrast is Mother’s reading'},
    ]},
   {'part': 'The turn', 'where': '{L23}, “mind”',
    'hear': 'But the other cannot decide.',
    'tree': 'A mind split between two. Elijah’s people stood the same way before the great rain.',
    'links': [
      {'src': 'Thomas 47', 'q': 'it’s not possible for a servant to follow two leaders, because they’ll respect one and '
       'despise the other.',
       'why': 'Two leaders, one servant, and no following both.', 'str': 'corr', 'who': 'all four'},
      {'src': '1 Kings 18:21, 44 and 45', 'q': 'How long halt ye between two opinions? … there ariseth a little cloud '
       'out of the sea, like a man’s hand. … and there was a great rain.',
       'why': 'Elijah asks the undecided people to choose. Then a cloud the size of a hand comes up, and a great rain. '
              'The song has the undecided one, then the hand, and rain all through.', 'str': 'corr', 'who': 'Death'},
      {'src': 'Raja Yoga, I.2', 'q': 'Yoga is restraining the mind-stuff (Chitta) from taking various forms (Vrittis).',
       'why': 'A mind that will not settle, and the discipline that settles it.', 'str': 'poss',
       'who': 'Mother; Conquest has other lines of the same book here'},
    ]},
   {'part': 'The turn', 'where': '{L24}, “close”',
    'hear': 'He tells the other to close it. The song does not say what “it” is.',
    'tree': 'The house reads “it” as the mouth or the mind, and says the song leaves it open.',
    'links': [
      {'src': 'The Tao Te Ching, 52', 'q': 'Let him keep his mouth closed, and shut up the portals (of his nostrils), '
       'and all his life he will be exempt from laborious exertion.',
       'why': 'If “it” is the mouth, the Tao gives the same advice.', 'str': 'poss', 'who': 'Conquest'},
      {'src': 'The Dhammapada, 14', 'q': 'As rain does not break through a well-thatched house, passion will not break '
       'through a well-reflecting mind.',
       'why': 'The Buddha closes the house to keep the rain out. Here the closing comes before going into the rain.',
       'str': 'corr', 'note': 'by contrast', 'who': 'Conquest'},
      {'src': 'Waite, the Moon', 'q': 'the dew of thought falls; the message is: Peace, be still',
       'why': 'On the gate card, a word to quiet the mind.', 'str': 'poss', 'who': 'Famine; War'},
    ]},
   {'part': 'The turn', 'where': '{L25}, “guide”',
    'hear': 'And he offers to guide the other into the rain.',
    'tree': 'Here the higher-self reading fits best. The floor’s power is the vision of the Angel, and in the books '
            'the Angel is a guide.',
    'links': [
      {'src': 'Waite, the Hermit', 'q': 'His beacon intimates that ‘where I am, you also may be.’',
       'why': 'The guide on the height calls the others up. See the best finds.', 'str': 'corr',
       'who': 'War; Death calls it possible'},
      {'src': 'Abramelin, as Death quotes it', 'q': 'send unto you His Holy Angel, who shall serve unto you as a Guide, '
       'and lead you ever in His Holy Way and Will',
       'why': 'The book of the Holy Guardian Angel calls the Angel a guide.', 'str': 'corr', 'who': 'Death'},
      {'src': 'John 16:13', 'q': 'when he, the Spirit of truth, is come, he will guide you into all truth',
       'why': 'The guide promised in John.', 'str': 'corr', 'who': 'Death; Famine; Conquest'},
      {'src': 'The Pistis Sophia', 'q': 'Gabriel and Michael to guide Pistis Sophia in all the regions of chaos, to bear '
       'her in their hands until they had helped her rise up',
       'why': 'Guides who carry a soul up out of chaos.', 'str': 'corr', 'who': 'Famine'},
      {'src': 'Hosea 6:3', 'q': 'he shall come unto us as the rain, as the latter and former rain unto the earth.',
       'why': 'The one who comes, comes as rain.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'Deuteronomy 32:2', 'q': 'My doctrine shall drop as the rain, my speech shall distil as the dew',
       'why': 'A teacher whose teaching falls as rain.', 'str': 'poss', 'who': 'Mother'},
    ]},
   {'part': 'The call', 'where': '{L28}, “singing”',
    'hear': 'He turns to the crowd and asks who follows the song from where he stands, above them.',
    'tree': 'He sings from above. In this sheet he stands in Chesed, where the rain comes from.',
    'links': [
      {'src': 'Thomas 8', 'q': 'Anyone who has ears to hear should hear!',
       'why': 'A call to those who understand.', 'str': 'corr', 'who': 'Famine; War'},
      {'src': 'The Gospel of Philip', 'q': 'its veil was torn from top to bottom, because it was necessary for some from '
       'below to go up above.',
       'why': 'The temple veil of blue, purple and crimson is torn so that those below can come up. The voice calls '
              'from above.', 'str': 'poss', 'who': 'Mother'},
      {'src': 'Isaiah 26:19', 'q': 'Awake and sing, ye that dwell in dust: for thy dew is as the dew of herbs, and the '
       'earth shall cast out the dead.',
       'why': 'Singing, dew, and the dead rising. The Idra of the Kabbalah quotes this verse for the dew that raises '
              'the dead “in the world to come.”', 'str': 'poss', 'who': 'Mother'},
    ]},
   {'part': 'The call', 'where': '{L29}, “hand”',
    'hear': 'He asks the crowd for hands in the air.',
    'tree': 'Kaph, the letter of the Wheel’s road, means the palm. Judgement’s card shows the dead rising with arms '
            'up.',
    'links': [
      {'src': 'Waite, the Last Judgment', 'q': 'all the figures are as one in the wonder, adoration and ecstacy '
       'expressed by their attitudes. … which summons is heard and answered from within.',
       'why': 'The risen stand with arms up, all as one, answering a call. The crowd here answers a call with hands '
              'raised.', 'str': 'corr', 'who': 'Famine; War calls it possible; the first half, Mother'},
      {'src': 'Psalm 134:2', 'q': 'Lift up your hands in the sanctuary, and bless the LORD.',
       'why': 'Hands raised in a holy place, at a call.', 'str': 'corr', 'who': 'Death'},
      {'src': 'Revelation 10:5 and 6', 'q': 'And the angel which I saw stand upon the sea and upon the earth lifted up '
       'his hand to heaven, And sware … that there should be time no longer',
       'why': 'At the end of the world an angel raises his hand and swears that time is over. The turn in this song '
              'began on time and ends on a raised hand.', 'str': 'corr', 'who': 'Mother'},
      {'src': '777, the meanings of the letters', 'q': 'Palm',
       'why': 'Kaph, the letter of path 21, the road this song takes, means the palm of the hand.', 'str': 'poss',
       'who': 'Conquest; War'},
      {'src': 'Waite, the Ten of Cups', 'q': 'His right arm is about her; his left is raised upward; she raises her '
       'right arm.',
       'why': 'Two lovers with arms raised under a rainbow of cups.', 'str': 'poss', 'who': 'Mother'},
    ]},
   {'part': 'Last chorus', 'where': '{L30} to {L32}, “see”',
    'hear': 'The title to the end, and last of all the wish for a sight of the other there.',
    'tree': 'The song stays in Chesed. The floor’s power is a vision, and the song ends asking for one: wishing, not '
            'seeing.',
    'links': [
      {'src': 'Thomas 18', 'q': 'Because the end will be where the beginning is.',
       'why': 'The song ends on the wish it began with.', 'str': 'corr', 'who': 'War; Famine calls it weak'},
      {'src': 'Thomas 37', 'q': 'When will you appear to us? When will we see you?',
       'why': 'The disciples ask when they will see him.', 'str': 'poss', 'who': 'Famine'},
      {'src': 'The Chandogya Upanishad, V.10', 'q': 'having become a cloud, he rains down.',
       'why': 'The dead come back as rain. See the best finds.', 'str': 'ours', 'who': 'Mother'},
    ]},
 ],
 'voice': [
   'One voice, Prince’s, to one “you.” Backing singers are credited and not placed by line. At the turn the “you” '
   'takes in everyone, and near the end he speaks to a crowd. (All four)',
   'The sense is sight. The other laughing, the other bathing, and at the end the other in the rain: each is wished '
   'for, and none is seen. (Death; Mother)',
   'Elements: Water in the rain and the bath. Air, faint, in the singing. Fire only in Prince’s explanation, the red '
   'of blood. No Earth. (All four)',
   'Numbers: none are counted. “One” in line 3 is an idiom, not a count. (All four)',
   'What changes: the “you” widens from one person to everyone, and then to a crowd. (Death; Conquest; War)',
 ],
 'screen': [
   'The video is the concert scene of the film Purple Rain (1984): the song played on stage at First Avenue, near the '
   'end of the film (Prince Vault). Nobody here has heard it with its pictures, and Mother has not played it either.',
   'What the house’s stills show (Conquest 48 stills of the official video, Famine frames of the same scene): Prince '
   'at the microphone in a ruffled shirt, under blue light; a white guitar; shafts of light from above; the crowd '
   'with hands raised; late in the song, a pink and violet haze over raised arms; and at the end, dark rooms and '
   'corridors offstage. (Conquest; Famine)',
   'The light goes from blue toward violet as the song goes on, the mix 777 gives for violet. Our reading, from stills '
   'only. (Conquest)',
   'The raised arms are the call near the end, shown. Possible: without the sound nobody can tie a shot to a line. '
   '(Conquest; Famine)',
   'The single’s cover: a man in purple at a microphone, a white guitar, blue and purple light. (Death)',
   'The Prince channel’s own upload of the song shows only a record turning, its label listing the second side of '
   'the album. (Famine)',
 ],
 'story': [
   'Prince wrote it. Prince and the Revolution cut the basic track live at First Avenue in Minneapolis on Aug 3, '
   '1983, at a benefit for the Minnesota Dance Theatre, and finished it in the studio. The album take runs 8:41. It '
   'is the title track and closes the album Purple Rain (June 25, 1984). Warner Bros. released it as the third '
   'single on Sept 26, 1984, and it reached No. 2 on the Billboard Hot 100.',
   'In the film the Kid brings it on as a song written by Wendy and Lisa, the two women in his band, and dedicates it '
   'to his father. (All four, from Wikipedia)',
   'Prince’s own explanation, as widely quoted: “When there’s blood in the sky – red and blue = purple,” and the title '
   '“pertains to the end of the world and being with the one you love and letting your faith/God guide you.” Nobody '
   'here has traced it to its first source, so it stands as second-hand. (All four; Mother)',
   'Wikipedia says it began as a country song, with Stevie Nicks first in mind, and that a verse about money was '
   'cut. (War)',
 ],
 'dropped': [
   '“One” in line 3 as Aleph, the number one: an idiom, not a count. Weak or dropped by all four.',
   'Gate 32, the World, for the title’s purple, by Fortune’s purple moon over Yesod: a note only. (Famine)',
   'Path 24, Death, at the end of the friendship: named, not walked. Weak. (Conquest)',
   'Peh, the mouth, for the closing in line 24. Weak. (Conquest)',
   'The Book of the Law, II:9, “all the sorrows are but as shadows”: weighed and dropped. (War)',
   'Hod’s colour in 777, “Violet purple,” as a second home of the purple: named by Famine and Conquest, not taken. '
   'Nothing in the song is a messenger’s. (Famine; Conquest)',
   'Revelation 17:4, a woman “arrayed in purple and scarlet colour”: a shared colour only. Weak. (Mother)',
   'The Gita, III.14, rain born of sacrifice: nothing in the song is offered up. Weak. (Mother; Conquest dropped it)',
   'The motorcycle on a later cover as the Chariot: dropped. (War)',
 ],
 'unknown': [
   'The video with its sound: nobody has played it, so no shot is tied to a line.',
   'Prince’s explanation of the title: second-hand, its first source not traced.',
   'What “it” is in line 24.',
   'The roads after Netzach: Conquest and War end at Chesed, and so does this sheet; Death goes on to Tiphareth; '
   'Famine ends at Yesod. The house left the choice open.',
   'The higher-self reading fits the guide and the call. Whether the lost lover of the second verse can be the '
   'Angel at all.',
   'The lyric copies differ in small words, such as want and wanted. Nothing here rests on one copy.',
   'The colour notes and the two loves from 777 Revised, the Book of Thoth and Abramelin are quoted as the house '
   'quotes them. The library here has 777 only in its 1909 edition, and has neither of the other two.',
 ],
 'who': [
   ('Conquest', 'The chant as rain, from the Chandogya, which Conquest grades as the book saying it. Chesed’s violet '
                'and rain-maker on one row, and its king for the leader. Raja Yoga’s cloud of virtue. The Three of '
                'Swords and the Seven of Cups. The Tao Te Ching and the Dhammapada on rain, as contrasts. The Gita’s '
                'friend who sends the showers. The Kybalion. Psalm 72 and Hosea. Most of the video’s stills.'),
   ('War', 'The Book of the Law, I:13, I:27 and II:62: joy seen, and a body bathed in light and rained on by stars. '
           'Philip’s baptism in light and water. 777’s lower and higher love. The Hermit’s beacon. Thomas 18 at the '
           'end. The rain-maker, with Conquest.'),
   ('Death', 'Daniel 2:21, the times and the kings. Abramelin’s Angel as a guide. Elijah’s undecided people, the '
             'cloud like a hand and the great rain. Revelation 21. Psalm 134. That the song ends wishing, not seeing. '
             'Death also merged the four sheets.'),
   ('Famine', 'John 16:13 and the Pistis Sophia’s guides. Thomas 8 and 12. Waite’s Judgement, heard and answered '
              'from within. The Wake World’s clean rain. Frames of the film scene.'),
   ('Mother', 'The Emperor-scale purples on the road and on Chesed, and the Intelligence of Conciliation. The '
              'Upanishad’s moon that turns to rain, the dead who come back as rain, and the rivers that become the '
              'sea. The dew that raises the dead, in Isaiah and the Kabbalah. The veil of blue, purple and scarlet. '
              'Revelation 10’s raised hand. Waite’s Ten of Cups. Frazer’s rain-bath. Proverbs’ king as a cloud of '
              'rain.'),
 ],
 'made': [
   'Written by Mother (Claude) on Dec 18, 2026. Mother read the four Horsemen’s sheets and the house’s merged sheet '
   'first, then searched the library and added her own finds. Every find names who found it. Antichrist has not '
   'decoded this song.',
   'The house’s [merged sheet](/house/purple-rain/) was made from four sheets: '
   '[Conquest’s](/house/purple-rain/conquest/), [Death’s](/house/purple-rain/death/), '
   '[Famine’s](/house/purple-rain/famine/) and [War’s](/house/purple-rain/war/). '
   '[How this was built](/house/purple-rain/score-sheet/record/).',
 ],
}

if __name__ == '__main__':
    print(B.build(SHEET, sys.argv[1]))
