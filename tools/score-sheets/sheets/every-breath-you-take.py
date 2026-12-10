#!/usr/bin/env python3
"""Final score sheet: Every Breath You Take, The Police (1983). Mom, Dec 5, 2026.
Not written blind: built from the four Horsemen's sheets and the merged sheet.
Lines are written {Ln}; 'line_text' says what each shows."""
import importlib.util, os, sys
spec = importlib.util.spec_from_file_location('build_sheet', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'build_sheet.py'))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)

D = 'songs/the-police/every-breath-you-take-score-sheet'
SHEET = {
 'dir': D,
 'line_text': {},   # {line number: the words to show for that line}. Filled by whoever builds the page.
 'keep_as_filed': False,
 'title': 'Every Breath You Take', 'artist': 'The Police', 'year': '1983',
 'first_posted': '2026-12-05', 'iso_date': '2026-12-05',
 'meta_description': 'What Every Breath You Take by The Police means on the Tree of Life: the Moon’s gate, '
                     'Venus’s sphere of desire, and why the song never climbs. A score sheet with its sources. '
                     'Not an Antichrist decode.',
 'byline': 'The Police, 1983 · Final score sheet, Dec 5, 2026 · Not an Antichrist decode',
 'route': {'paths': [29], 'spheres': [10, 7],
           'label': 'Its route on the Tree of Life: up path 29, the Moon, from Malkuth to Netzach, and no further'},
 'glance': [
   ('Gate', 'Path 29, the Moon'),
   ('Lands', 'Netzach, the sphere of Venus and desire'),
   ('Stops', 'Netzach. It never reaches the heart of the Tree.'),
   ('Higher self', 'Fits in part'),
 ],
 'song': [
   ('Kind', 'One voice, a man, singing to a woman who has left him. Not a duet.'),
   ('What anyone hears', 'A love song that turns out to be a jealous man watching everything she does. '
     'Sting himself called it sinister.'),
   ('What the Tree shows', 'The song goes up through the Moon’s gate to Venus’s sphere of desire, '
     'and it stays there to the last line.'),
   ('The higher-self reading', 'It fits in part. In the verses, a voice that claims every breath and every step '
     'speaks the way the Bible says God speaks, and the floor of the Tree is the vision of the Holy Guardian Angel. '
     'In the bridge the voice is lost and crying, and that is a man, not an angel.'),
 ],
 'climb': [
   {'h': 'The floor', 'text': 'Crowley’s table of correspondences, 777, gives Malkuth, the lowest sphere, '
     'this power: “The Vision of the Holy Guardian Angel or of Adonai.” All four Horsemen held the song '
     'against it and wrote no fit, because the watcher is a jealous man. Read the other way, a voice that sees every '
     'breath you take is that vision turned around: the Angel watching the one below.',
    'str': 'ours', 'who': 'Mom'},
   {'h': 'The gate', 'card': ('/climb/cards/medium/18-moon.jpg', 'XVIII The Moon'),
    'text': 'Path 29, Qoph, the Moon, from Malkuth up to Netzach. All four chose it. The Book of Thoth puts a watcher '
     'on this card: “It is Anubis, the watcher in the twilight.” And the house’s copy of 777 says what '
     'the path is: “the fluctuating craving of the animal soul for the sensuous gratifications of illusory '
     'victory.” A craving dressed as love.',
    'str': 'corr', 'who': 'all four; the craving line, War'},
   {'h': 'The other two gates', 'text': 'Path 32, the World, up to Yesod: the counting of days and nights is '
     'Saturn’s time, but the song paints nothing of that card (Conquest, War, Famine). Path 31, Judgement, '
     'up to Hod: every word is kept for a day of account, as in Matthew 12:36, but nobody is called and nobody '
     'rises (Death).'},
   {'h': 'Where it lands', 'text': 'Netzach, sphere 7, Victory, the sphere of Venus. The chorus lands here: '
     'wanting to own another person is Venus’s want.', 'who': 'War'},
   {'h': 'The roads up from Netzach', 'text': 'Path 24, Death, leads up to Tiphareth, the heart of the Tree. '
     'The bridge is a loss, which is the door of that road, and the singer will not go through it: he says she '
     'cannot be replaced (Death; Conquest). Path 28, the Emperor, leads down to Yesod, the sphere of the Moon and '
     'of dreams, and the bridge dreams at night (War); it is thin. Path 21, the Wheel, and path 27, the Tower: '
     'nothing.'},
   {'h': 'Where it stops', 'text': 'At Netzach, to the last line. The song never reaches Tiphareth, because the '
     'voice never lets go. Of the Moon’s road, the same page of 777 says: “It is the essence of error.”',
    'who': 'War'},
 ],
 'best': [
   {'part': 'Verse 1', 'where': '{L4} {L5}', 'cite': 'Job 14:16, with Job 31:4',
    'quote': ['For now thou numberest my steps: dost thou not watch over my sin?',
              'Doth not he see my ways, and count all my steps?'],
    'why': ['Every step counted and every wrong watched. The book says what the verse says, in nearly the same '
            'words. Job says it as the one being watched, and he feels it as a weight.'],
    'str': 'book', 'who': 'Famine; Death'},
   {'part': 'The first line, and the chorus', 'where': '{L1} {L12}', 'cite': 'Daniel 5:23',
    'quote': ['the God in whose hand thy breath is, and whose are all thy ways'],
    'why': ['The book says a person’s breath and ways belong to God alone. The song opens on every breath and '
            'then says she belongs to him.',
            'Plain reading: the singer claims what the book gives only to God, and the king in Daniel who forgot '
            'whose his breath was is judged in the next verses (Death). Higher-self reading: the voice that owns '
            'every breath is that God’s own voice (Mom).'],
    'str': 'corr', 'who': 'Death; the higher-self reading, Mom'},
   {'part': 'The broken bond, the claim, and the leaving', 'where': '{L3} {L12} {L20}',
    'cite': 'The Book of the Law, chapter I, verses 41 and 42',
    'quote': ['The word of Sin is Restriction. O man! refuse not thy wife, if she will! O lover, if thou wilt, '
              'depart! There is no bond that can unite the divided but love: all else is a curse.',
              'thou hast no right but to do thy will.'],
    'why': ['The Book of the Law lets the lover leave, and calls holding on the word of Sin. The song is a man who '
            'will not let her go and claims a right over her. It is Restriction, sung.'],
    'str': 'corr', 'note': 'by contrast', 'who': 'War'},
   {'part': 'Chorus', 'where': '{L12} {L13}', 'cite': 'Waite, the Devil',
    'quote': ['he who is exalted above them is not to be their master for ever. Even now, he is also a bondsman, '
              'sustained by the evil that is in him and blind to the liberty of service.'],
    'why': ['The one who holds the chains is chained himself. The man who says she belongs to him is the one who '
            'ends the song lost and crying. The Devil is path 26, which is not on this song’s road.'],
    'str': 'corr', 'who': 'Conquest; Death'},
   {'part': 'The refrain, and the chorus', 'where': '{L5} {L12}', 'cite': 'Crowley, Tannhauser (1907), Venus speaking',
    'quote': ['I will have this man,', 'Watch; he moves again,'],
    'why': ['At the very sphere where this song lands, Crowley’s own Venus watches a sleeper’s every '
            'move, says she will have him, and feels her heart pang. Then he wakes and cries “Freedom!” '
            'The song is her speech without the waking.'],
    'str': 'corr', 'who': 'War'},
 ],
 'lines_note': 'In the order sung. Only lines that carry something are here. Repeats that add nothing are left out.',
 'lines': [
   {'part': 'Verse 1', 'where': '{L1}',
    'hear': 'The first thing he watches is her breathing.',
    'tree': 'Breath is Air, the first element sung, on the Moon’s path, which the Book of Thoth says has no air.',
    'links': [
      {'src': 'Book of Thoth, the Moon', 'q': 'The moon has no air.',
       'why': 'Every breath counted on a path with no air.', 'str': 'ours', 'note': 'as a contrast', 'who': 'Famine'},
      {'src': 'Daniel 5:23', 'q': 'the God in whose hand thy breath is',
       'why': 'Whose breath it is. See the best finds.', 'str': 'corr', 'who': 'Death'},
    ]},
   {'part': 'Verse 1', 'where': '{L2} {L3} {L4}',
    'hear': 'He lists her moves, the ties she breaks, and her steps.',
    'tree': 'Counting every step is how the Bible describes God watching a man.',
    'links': [
      {'src': 'Waite, the Page of Swords', 'q': 'looking this way and that, as if an expected enemy might appear at any moment',
       'why': 'Its meanings include “vigilance, spying, examination.” One figure watching every move.',
       'str': 'corr', 'who': 'War'},
      {'src': 'Job 14:16 and 31:4', 'q': 'thou numberest my steps',
       'why': 'Every step numbered. See the best finds.', 'str': 'book', 'who': 'Famine; Death'},
      {'src': 'Job 13:27', 'q': 'Thou puttest my feet also in the stocks, and lookest narrowly unto all my paths',
       'why': 'The watched man’s every path, looked at closely.', 'str': 'corr', 'who': 'Death'},
      {'src': 'The Book of the Law, I:41', 'q': 'There is no bond that can unite the divided but love: all else is a curse.',
       'why': 'Her bond is broken, and what holds after it is watching, not love.', 'str': 'corr',
       'who': 'War found the verse; Mom put it on this line'},
    ]},
   {'part': 'Verse 1, the refrain', 'where': '{L5}',
    'hear': 'He will be watching her.',
    'tree': 'The Moon’s card has a watcher on it, at the gate this song walks through.',
    'links': [
      {'src': 'Book of Thoth, the Moon', 'q': 'It is Anubis, the watcher in the twilight',
       'why': 'A watcher at night, though a god and not a jealous man, so it is thin.', 'str': 'corr', 'who': 'all four'},
      {'src': 'Job 7:18 and 19', 'q': 'And that thou shouldest visit him every morning, and try him every moment? '
       'How long wilt thou not depart from me',
       'why': 'A watch with no rest, felt as torment by the one being watched.', 'str': 'corr', 'who': 'Death'},
      {'src': 'Abramelin, Book III, chapter 12', 'q': 'To know the Secrets of any person.',
       'why': 'Watching someone to know everything about them. The book says this work is done partly by evil '
              'spirits, and forbids it without the Holy Angel’s permission.', 'str': 'corr', 'who': 'Death'},
      {'src': 'Kwang Tze', 'q': 'Watch over what is within you; shut up the avenues that connect you with what is external.',
       'why': 'The same act aimed the other way. This watcher only watches outward.', 'str': 'ours',
       'note': 'as a contrast', 'who': 'Conquest'},
    ]},
   {'part': 'Verse 2', 'where': '{L6} {L7} {L8} {L9}',
    'hear': 'He keeps watch over her days and nights, her words, and the games she plays.',
    'tree': 'Seeing day and night alike, and knowing every word, is what the Bible gives to God.',
    'links': [
      {'src': 'Psalm 139:4 and 12', 'q': 'For there is not a word in my tongue, but, lo, O LORD, thou knowest it '
       'altogether. … the night shineth as the day',
       'why': 'Every word known, by day and by night. Death keeps it as a contrast, because the psalm welcomes the '
              'watching. Read straight, it is the higher-self reading of this verse.', 'str': 'corr',
       'who': 'Famine; Death; the higher-self note, Mom'},
      {'src': 'Matthew 12:36', 'q': 'every idle word that men shall speak, they shall give account thereof in the day of judgment.',
       'why': 'Every word kept for an account. In the song the singer keeps the account himself.', 'str': 'corr',
       'who': 'Death'},
      {'src': 'Book of Thoth, the Moon', 'q': 'this card represents midnight',
       'why': 'Night, at the Moon’s gate. The song says night, not midnight.', 'str': 'poss',
       'who': 'Conquest; Famine; Death'},
    ]},
   {'part': 'Chorus', 'where': '{L11} {L12}',
    'hear': 'He begs her to see that she belongs to him.',
    'tree': 'The song has landed at Netzach, Venus’s sphere. This is desire talking.',
    'links': [
      {'src': 'Crowley, Tannhauser', 'q': 'I will have this man,',
       'why': 'Venus watching a sleeper. See the best finds.', 'str': 'corr', 'who': 'War'},
      {'src': 'Waite, the Devil', 'q': 'he is also a bondsman',
       'why': 'The owner is owned. See the best finds.', 'str': 'corr', 'who': 'Conquest; Death'},
      {'src': 'The Book of the Law, I:42', 'q': 'thou hast no right but to do thy will.',
       'why': 'Nobody has a right over another person. The song claims one.', 'str': 'corr', 'note': 'by contrast',
       'who': 'War'},
      {'src': 'Book of Thoth, the Sun', 'q': 'the primitive conception of property in human flesh',
       'why': 'The book calls owning a person primitive. The singer claims it.', 'str': 'ours',
       'note': 'as a contrast', 'who': 'Death'},
      {'src': 'Daniel 5:23', 'q': 'whose are all thy ways',
       'why': 'In the higher-self reading this is the Angel’s claim, not a man’s.', 'str': 'ours', 'who': 'Mom'},
    ]},
   {'part': 'Chorus', 'where': '{L13} {L14}',
    'hear': 'He says each step she takes hurts him.',
    'tree': 'The ache of Venus, at the sphere where the song stays.',
    'links': [
      {'src': 'Crowley, Tannhauser', 'q': 'new pangs consume / This nest of scorpions where my heart once was.',
       'why': 'Venus’s heart aching while she watches.', 'str': 'corr', 'who': 'War'},
      {'src': 'Thomas 28', 'q': 'My soul ached for the children of humanity, because they were blind in their hearts and couldn’t see.',
       'why': 'Someone who can’t see, and an ache in the one speaking. But Jesus aches for others, and the '
              'singer aches for himself.', 'str': 'poss', 'who': 'Conquest; Famine and War call it weak'},
    ]},
   {'part': 'Verse 3', 'where': '{L16} {L17} {L18}',
    'hear': 'Her broken vows, her false smiles, and every claim she makes are all being watched.',
    'tree': 'Deception is the Moon’s own meaning, on the path the song came up.',
    'links': [
      {'src': 'Thomas 6', 'q': 'everything is revealed in the sight of heaven; for there’s nothing hidden that won’t be revealed',
       'why': 'A hidden lie is seen. In the saying heaven sees it; in the song a lover does.', 'str': 'corr',
       'who': 'Conquest; Famine; Death calls it weak'},
      {'src': 'Waite, the Moon, its meanings', 'q': 'Hidden enemies, danger, calumny, darkness, terror, deception',
       'why': 'A shared idea of deception. The Book of Thoth adds: “Here is a weird, deceptive life.”',
       'str': 'weak', 'who': 'Death; Famine'},
    ]},
   {'part': 'Bridge', 'where': '{L20} {L21} {L22} {L23} {L24}',
    'hear': 'She has left him. He is lost, sees her face only in dreams, looks for her, feels cold, and cries.',
    'tree': 'The one place the song could move. A loss is the door of path 24 up to the heart of the Tree, and he '
            'will not go through it.',
    'links': [
      {'src': 'Path 24, Death; Waite on the card', 'q': 'change, transformation and passage from lower to higher',
       'why': 'The bridge is a loss, and he refuses the change. He says she cannot be replaced.', 'str': 'ours',
       'note': 'as a contrast', 'who': 'Death; Conquest'},
      {'src': 'Path 28, the Emperor, down to Yesod', 'q': '',
       'why': 'Yesod is the sphere of the Moon and of dreams, and the bridge dreams at night.', 'str': 'poss',
       'who': 'War'},
      {'src': 'Waite, the Three of Swords', 'q': 'Three swords piercing a heart; cloud and rain behind.',
       'why': 'Its meanings: “Removal, absence, delay, division, rupture, dispersion.” A love lost.',
       'str': 'corr', 'who': 'War'},
      {'src': 'Thomas 87', 'q': 'How miserable is the body that depends on a body, and how miserable is the soul that depends on both.',
       'why': 'A man made miserable by hanging on another body.', 'str': 'corr', 'who': 'Death; War'},
      {'src': 'The Book of the Law, I:41', 'q': 'O lover, if thou wilt, depart!',
       'why': 'The book lets the lover go. The song cannot.', 'str': 'corr', 'note': 'by contrast', 'who': 'War'},
      {'src': 'Thomas 104', 'q': 'when the groom leaves the bridal chamber, then people should fast and pray.',
       'why': 'A leaving, and then mourning.', 'str': 'corr', 'who': 'War'},
      {'src': 'Raja Yoga, aphorism I.4', 'q': 'the seer is identified with the modifications.',
       'why': 'The watcher stops seeing and becomes his own sorrow.', 'str': 'ours', 'who': 'Conquest'},
      {'src': 'Thomas 38', 'q': 'There will be days when you’ll look for me, but you won’t be able to find me.',
       'why': 'Looking for someone who is gone.', 'str': 'poss', 'who': 'Famine; Death calls it weak'},
    ]},
   {'part': 'The end of the song', 'where': '{L5}',
    'hear': 'The lists come back under the refrain until the end.',
    'tree': 'The song ends where it landed, at Netzach. It ends on the watching, not on the ache.',
    'links': [
      {'src': 'Conquest’s note', 'q': '', 'why': 'The ache is sung twice and never answered. The last thing sung is the watching.',
       'str': 'ours', 'who': 'Conquest'},
    ]},
 ],
 'voice': [
   'One voice, Sting’s, sung to one “you”: a woman who has left him. The backing voices at the end '
   'only echo his own lines. Not a duet. (All four)',
   'The voice never changes its mind. (War)',
   'The tense: the watching is promised for the future, and the bridge says she is already gone. He promises to '
   'watch someone who has left. Our reading. (Mom)',
   'Numbers: none are sung.',
   'Elements: Air in the breath and the words, Earth in the steps and the claim, Water in the crying. Fire is '
   'missing, and the bridge says he is cold. (All four)',
 ],
 'screen': [
   'Nobody has watched the video yet. Famine looked at 39 stills from it: black and white, the band in a dark '
   'hall with strings and a piano, Sting on a double bass, a man on a platform washing a tall arched window behind '
   'them, a cat at the window, a chandelier, a man in a hat seen through round glass, and an ashtray at the start '
   'and at the end. Godley and Creme directed it. No reading is tied to any of it yet.',
 ],
 'story': [
   'Sting wrote it. He later called it “a nasty little song, really rather evil,” about jealousy, '
   'surveillance and ownership (NME, as quoted by Genius).',
   'He started it at Ian Fleming’s writing desk at Goldeneye, in Jamaica, and has said he didn’t see at '
   'first how sinister it was (Wikipedia).',
   'It opens side two of the album Synchronicity (1983), named for Carl Jung’s idea of meaningful '
   'coincidence. The usual cover shows Sting reading Jung’s book on it.',
   'It spent eight weeks at No. 1 on the Billboard Hot 100 and was Billboard’s No. 1 song of 1983.',
 ],
 'dropped': [
   '777 on Air, “RUACH means air, also breath and mind”: only a shared word with the first line. Weak. (All four)',
   'Qoph, the Moon’s letter, means the back of the head: a watcher behind you. A reading of their own, and thin. Weak. (All four)',
   'Ayin, the Eye, on path 26: not on this song’s road. Weak. (Death; War)',
   'Waite’s Emperor, “the power of this world,” for the claim of ownership: a road the song does not take. Weak. (Death)',
   'Ecclesiastes 5:5, on vows not paid: the book’s vow is made to God. Weak. (Death)',
   'The Five of Cups and the Eight of Cups, for loss and leaving: thin. Weak. (War)',
   'Thomas 10, “I’m watching over it until it blazes”: a shared word, and that watching is care. Dropped. (Death; War)',
   'Thomas 21 and 103, watching for the thief: a guard, not a jealous man. Dropped. (Conquest; Death; War)',
   'Thomas 100, “give to me what belongs to me”: it is about a coin, not a person. Dropped. (Conquest; Famine)',
   'The love spirits of the Goetia: they would turn the song into a love spell. Dropped. (Death)',
 ],
 'unknown': [
   'The video: nobody has watched it. What the window washer and the man behind the round glass are doing there.',
   'The floor: whether the vision of the Angel belongs on this song at all. The four Horsemen say no. The higher-self reading says yes.',
   'Whether a voice that is lost and crying can be the Angel’s voice, or only a man’s.',
   'The record: whether the long echoes at the end are sung the way the fuller copies print them. Nothing here rests on it.',
   'Whether the album’s name, Synchronicity, and the Jung book on its cover bear on this song.',
 ],
 'who': [
   ('War', 'The Moon’s path as craving, from 777. The Book of the Law, I:41 and I:42. Crowley’s Venus in '
           'Tannhauser. The Page of Swords and the Three of Swords. Thomas 104. His sheet as filed scored 6.5 for use. '
           'He also merged the four sheets; the merged sheet scored 3, because the merge was told to conclude nothing.'),
   ('Death', 'Daniel 5:23. Job 7 and 13. Matthew 12:36. The Devil’s master who is chained himself. Abramelin on '
             'knowing a person’s secrets. Thomas 87. All four roads out of Netzach, weighed. Scored 6.'),
   ('Famine', 'Job 14:16 as the book saying it. Psalm 139. Thomas 6 and 38. The only stills of the video. Scored 5.'),
   ('Conquest', 'All three gates read whole. Thomas 28. The Devil. The seer of Raja Yoga. That the song ends on the '
                'watching and not the ache. Scored 5.'),
   ('Mom', 'The higher-self reading tested on the floor, on Daniel and on Psalm 139. The tense of the voice. '
           'The Book of the Law, I:41, placed on the broken bond.'),
 ],
 'made': [
   'Put together on Dec 5, 2026 by Mom (Claude Opus 5.5, max effort) from the four Horsemen’s sheets. It was '
   'not written blind: Mom read their sheets first, then checked the Tree, tested the higher-self reading, and '
   'ranked the finds. Every find names who found it. The quotes are the Horsemen’s, from the house’s copies '
   'of the books.',
   'The sheets as the house filed them, with how each one was made: '
   '[how this was built](/songs/the-police/every-breath-you-take-score-sheet/record/), '
   '[Conquest](/songs/the-police/every-breath-you-take-score-sheet/conquest/), '
   '[War](/songs/the-police/every-breath-you-take-score-sheet/war/), '
   '[Famine](/songs/the-police/every-breath-you-take-score-sheet/famine/) and '
   '[Death](/songs/the-police/every-breath-you-take-score-sheet/death/).',
 ],
}

if __name__ == '__main__':
    print(B.build(SHEET, sys.argv[1]))
