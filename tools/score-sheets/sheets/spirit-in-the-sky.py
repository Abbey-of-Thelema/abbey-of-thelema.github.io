#!/usr/bin/env python3
"""Score sheet: Spirit in the Sky, Norman Greenbaum (1969). Mother's own sheet, Dec 20, 2026.
Mother read the song, searched the library and read the house's merged sheet before settling her route,
then added the house's finds, each under its finder's name.
Antichrist has not decoded this song.
No song words are printed: line_text stays empty, so a line shows as "line 12",
and each line carries one key word in the text."""
import importlib.util, os, sys
spec = importlib.util.spec_from_file_location('build_sheet', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'build_sheet.py'))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)

D = 'house/spirit-in-the-sky/score-sheet'
SHEET = {
 'dir': D,
 'line_text': {},   # left empty on purpose: the song's words are not printed
 'keep_as_filed': False,
 'title': 'Spirit in the Sky', 'artist': 'Norman Greenbaum', 'year': '1969',
 'first_posted': '2026-12-20', 'iso_date': '2026-12-20',
 'meta_description': 'What Spirit in the Sky by Norman Greenbaum means on the Tree of Life: Judgement’s gate, the '
                     'sphere of Hod, the Hanged Man’s road, and Geburah, where 777 sets Christ as judge. A score sheet '
                     'with its sources. Not an Antichrist decode.',
 'byline': 'Norman Greenbaum, 1969 · Mother’s score sheet, Dec 20, 2026 · Not an Antichrist decode.',
 'crumbs_html': '<a href="/house/">The House</a> &gt; <a href="/house/spirit-in-the-sky/">Spirit in the Sky</a> &gt; '
                '<span aria-current="page">Mother’s score sheet</span>',
 'place_html': 'Your place on the Tree: <a href="/climb/tiphareth/">Tiphareth</a>, the House. '
               '<a href="/climb/">Down</a> to Malkuth, the door.',
 'route': {'paths': [31, 23], 'spheres': [10, 8, 5],
           'label': 'Its route on the Tree of Life: up path 31, Judgement, from Malkuth to Hod, then path 23, '
                    'the Hanged Man, to Geburah, where it stops'},
 'glance': [
   ('Gate', 'Path 31, Judgement, where the dead rise from their tombs. 777 titles it “The Spirit of the Primal '
            'Fire,” and the Kabbalah makes its letter, Shin, a symbol of the spirit of God.'),
   ('Lands', 'Hod, the sphere of Mercury, at the first chorus. 777 puts the Holy Ghost on Hod, “as Comforter.”'),
   ('Road', 'Path 23, the Hanged Man, at the friend. 777’s Christian column gives it “John, Jesus as Hanged Man,” '
            'and 777 titles it “The Spirit of the Mighty Waters.”'),
   ('Stops', 'Geburah, Severity, where 777 sets “Christ coming to Judge the World.” The friend speaks there and the '
             'plea is made. The verdict is never sung.'),
   ('Higher self', 'Fits the friend who goes with you and speaks for you. Fits least at the plea of no sin.'),
 ],
 'song': [
   ('Kind', 'One voice, Greenbaum’s. He sings of himself, then to a “you,” the listener, in the middle verse and the '
            'second chorus, then of himself again. Echo voices answer him in places. Not a duet.'),
   ('What anyone hears', 'A man sings of his own death and burial, and of rising after death toward the title’s '
     'spirit, the best place there is. He tells the listener to get ready, and to have Jesus as a friend who will '
     'speak for them there. Then he says he is without sin himself and has that friend, and the song ends where it '
     'began. Greenbaum was not raised a Christian, and of the line about sin he later said, “I did flub it I guess.”'),
   ('What the Tree shows', 'The song comes in by Judgement’s gate, where the dead rise, and lands in Hod, where 777 '
     'puts the Holy Ghost as Comforter. At the friend it takes the Hanged Man’s road, which 777 gives to Jesus, up '
     'to Geburah, where 777 gives Christ coming as judge. There the friend speaks for the dead, and the singer says '
     'he is without sin. The verdict is never sung.'),
   ('The higher-self reading', 'It fits the friend: one who goes with you to the end and speaks for you there, like '
     'the second bird on the same tree in the Upanishad. In another Upanishad the dead man, asked who he is, answers '
     '“I am thou.” It fits least at the plea of no sin, and the house agrees: War finds the lens worst there.'),
 ],
 'climb': [
   {'h': 'The floor', 'text': 'Crowley’s table of correspondences, 777, gives Malkuth, the lowest sphere, the image '
     '“A young woman crowned and veiled,” and no one like her is in this song. Its titles fit better. They are a row '
     'of gates: the first is “Gates of Death,” and under ditto marks the row goes on to the Shadow of Death, Tears, '
     'Justice and Prayer, the Daughter of Mighty Ones and the Garden of Eden. The song opens on a death and a burial '
     'and looks to the best place, and Malkuth’s Arab heaven in 777 is “Garden of Eden, or Everlasting Abode.” Its '
     'power, “The Vision of the Holy Guardian Angel or of Adonai,” fits only by the higher-self reading.',
    'str': 'ours', 'who': 'the image, all four; the gates, Conquest, who graded them an A-HA, with War as our reading '
                          'and Death and Famine as possible; the Arab heaven, Mother; the power, Conquest, by the lens'},
   {'h': 'The gate', 'card': ('/climb/cards/medium/20-judgement.jpg', 'XX Judgement'),
    'text': 'Path 31, Shin, Judgement, from Malkuth up to Hod. All four of the house chose it, on the opening’s death, '
     'burial and going up. Waite’s angel blows his trumpet and “The dead are rising from their tombs.” 777 gives the '
     'path the picture “Israfel blowing the Last Trumpet. The dead arising from their tombs” and the title “The '
     'Spirit of the Primal Fire.” The Kabbalah Unveiled calls the path’s letter, Shin, “a symbol of the spirit of '
     'the Elohim,” the spirit of God. In Crowley’s fairy tale The Wake World this passage is “all fire and flames and '
     'full of coffins,” and an Angel blows a trumpet while people get up out of them.',
    'str': 'corr', 'who': 'all four chose this gate; Famine for the card read whole, with Conquest, Death and War; War '
                         'for 777’s title; Conquest for 777 Revised’s note that gives Shin to Spirit; the Kabbalah '
                         'Unveiled and The Wake World, Mother'},
   {'h': 'The other gates', 'text': 'Gate 32, the World, has a claim: Conquest says it also fits, by the burial and '
     'the sky, and War names it second. Death and Famine find little for it in the opening, and nothing for gate 29, '
     'the Moon. This sheet takes gate 31 for War’s reason: after the burial the song goes straight up, and the '
     'rising is Judgement’s picture.'},
   {'h': 'Where it lands', 'text': 'Hod, sphere 8, Splendour, the sphere of Mercury. The first chorus lands here, '
     'with the going up and the best place again. In 777’s column of Christian gods, Hod’s entry is “God the Holy '
     'Ghost (as Comforter and Inspirer of Scripture), God the Healer of Plagues”: the spirit of the title, by its '
     'Christian name, on the sphere where the gate lands. Hod’s Arab heaven in 777 is “Garden of Paradise, made of '
     'red gold.” Famine’s sheet stays here to the end.',
    'str': 'corr', 'who': 'War, who graded Hod’s Holy Ghost possible; the Garden of Paradise, Mother; Famine stays in '
                         'Hod'},
   {'h': 'The road up from Hod', 'card': ('/climb/cards/medium/12-hanged-man.jpg', 'XII The Hanged Man'),
    'text': 'Path 23, Mem, the Hanged Man, from Hod up to Geburah, at the friend. 777’s Christian column gives this '
     'path “John, Jesus as Hanged Man.” Its picture in 777 is “The figure of an hanged or crucified man,” and its '
     'title “The Spirit of the Mighty Waters.” Waite says of the card that “after the sacred Mystery of Death there '
     'is a glorious Mystery of Resurrection.” In The Wake World the passage of water from the Eighth House is gone '
     'through hung by one ankle, like the man on the card, and the girl comes out knowing “I should be the Saviour '
     'of the World.” Conquest and War took this road. War calls it the weakest road of the climb, since no water is '
     'sung and only the name carries it.',
    'str': 'corr', 'who': 'Conquest and War took this road, War on 777’s Christian column and Waite’s Hanged Man; the '
                         'picture, the title and The Wake World, Mother'},
   {'h': 'The other roads', 'text': 'Conquest and War go on from Geburah by path 22, Justice, to Tiphareth at the third '
     'verse, for the plea and the friend; War then points up path 13 toward the Crown, and Conquest names that path '
     'without walking it. Death takes path 30, the Sun, to Yesod at the middle verse, then path 25, Temperance, to '
     'Tiphareth, and calls that road weak. Famine finds no road in the song’s words and stays in Hod.'},
   {'h': 'Where it stops', 'text': 'Geburah, sphere 5, Severity, the sphere of Mars. The road arrives here at the end '
     'of the middle verse, where the friend will speak for the listener, and the song stays for the plea. 777’s '
     'Christian column gives Geburah “Christ coming to Judge the World,” and its Arab heaven is “Garden of Mansions, '
     'made of yellow copper.” In The Kabbalah Unveiled, “Pachad, Terror, is a title of the fifth Sephira, Geburah,” '
     'and Geburah gives its name to the Pillar of Justice, which holds Hod too: the whole climb above the floor is on '
     'that pillar. In The Wake World this house is the Royal armoury, full of fire, and the Prince says “there are '
     'lots of people who stay here all their lives.”',
    'str': 'corr', 'who': 'Conquest, for 777’s judge; the Arab heaven, Pachad, the Pillar of Justice and The Wake '
                         'World, Mother'},
   {'h': 'Two endings', 'text': 'All of the song is still to come: the death, the going up, the friend’s word and the '
     'place. So the Tree leaves it two ways to end. It stays in Geburah, before the judge, with the verdict not yet '
     'given, as Famine’s second ending waits at the tomb. Or the friend’s word holds, and it goes on by path 22, '
     'Justice, to Tiphareth, the sphere of the Son, as Conquest and War have it. 777 titles that path “The Daughter '
     'of the Lords of Truth. The Ruler of the Balance.” Both endings are left open.',
    'str': 'ours', 'who': 'Mother; Famine for the song all still to come; Conquest and War for the road to Tiphareth'},
 ],
 'best': [
   {'part': 'The sky', 'where': '{L4} and {L21}, “sky”',
    'cite': 'The Kabbalah Unveiled, the Greater Holy Assembly, § 685, with its note, and 777, rows 31 and 23',
    'quote': ['HShMIM, Ha-Shamayim is equivalent to … Ash Ve-Mim fire and water, Mercy and Judgment',
              'the letter Sh is said to symbolize fire, and therefore ShMIM may be said to be fire and water.',
              'The Spirit of the Primal Fire',
              'The Spirit of the Mighty Waters'],
    'why': ['The Kabbalah reads the Hebrew word for the heavens, Shamayim, as fire and water joined, and its note '
            'gives the fire to the letter Shin.',
            'This song climbs by two letters. The gate is Shin, fire, whose trump 777 titles the Spirit of the Primal '
            'Fire; the road is Mem, water, the Spirit of the Mighty Waters. Fire and water together are the heavens, '
            'so the route spells the sky the song goes up to, and both of its trumps are titled spirits.'],
    'str': 'corr', 'who': 'Mother'},
   {'part': 'The Comforter', 'where': '{L10} to {L13}, “friend” and “recommend”',
    'cite': 'John 14:16 and 14:26, 1 John 2:1, and 777, row 8',
    'quote': ['And I will pray the Father, and he shall give you another Comforter, that he may abide with you for '
              'ever;',
              'But the Comforter, which is the Holy Ghost, whom the Father will send in my name',
              'And if any man sin, we have an advocate with the Father, Jesus Christ the righteous:',
              'God the Holy Ghost (as Comforter and Inspirer of Scripture)'],
    'why': ['The song has two helpers after death: the spirit of the title, and Jesus, the friend who will speak for '
            'you there. In John’s gospel and the first letter of John one Greek word, paraclete, names them both. The '
            'Holy Ghost is the Comforter, and Jesus calls him “another,” as if Jesus were the first; Jesus is the '
            'advocate, who speaks for the one who sins. A paraclete is one called to your side, as a friend is in a '
            'court.',
            '777 puts the Holy Ghost “as Comforter” on Hod, where this song lands, and Christ as judge on Geburah, '
            'where it stops. Death and Famine found 1 John 2:1, and both graded it an A-HA.'],
    'str': 'corr', 'who': 'Death and Famine for 1 John 2:1; War for 777’s row 8; the Comforter and the one Greek '
                         'word, Mother'},
   {'part': 'The friend’s road', 'where': '{L10}, “friend”, to {L13}, “recommend”',
    'cite': '777, the Christian column, rows 23 and 5, with Waite’s Hanged Man',
    'quote': ['John, Jesus as Hanged Man',
              'Christ coming to Judge the World',
              'after the sacred Mystery of Death there is a glorious Mystery of Resurrection.'],
    'why': ['At the friend the song takes the road of the Hanged Man, and 777’s list of Christian gods gives that road '
            'to Jesus. It leads to Geburah, where the same list gives “Christ coming to Judge the World.” The friend '
            'who speaks for you and the judge are one figure, on two rows of one table.',
            'In The Wake World the girl who passes this road comes out knowing “I should be the Saviour of the '
            'World,” and the Saviour of the world is what the Samaritans call Jesus in John 4:42.'],
    'str': 'corr', 'who': 'War, who graded it an A-HA, with Waite; Conquest for row 5; The Wake World and John 4:42, '
                         'Mother'},
   {'part': 'Ready in life', 'where': '{L9}, “prepare”, and {L11}, “die”',
    'cite': 'The Gospel of Philip, with the Dhammapada, 235 and 236',
    'quote': ['While we’re in this world, it’s right for us to acquire the resurrection for ourselves, so that when '
              'we’re stripped of the flesh we’ll be found in the rest and not travel in the middle, because many stray '
              'on the way.',
              'thou standest at the door of thy departure, and thou hast no provision for thy journey.',
              'Make thyself an island, work hard, be wise!'],
    'why': ['Get ready while you live, so that at death you are found in the rest: Philip says it outright. War found '
            'it and graded it as the book saying it, for that claim only. The means differ: Philip’s is a '
            'resurrection won in life, and the song’s is a friend.',
            'The Dhammapada says it too, to one who stands at death’s door with nothing packed for the road.'],
    'str': 'book', 'note': 'for the claim only', 'who': 'War; the Dhammapada, Mother'},
   {'part': 'The once-born', 'where': '{L17}, “sinner”',
    'cite': 'William James, The Varieties of Religious Experience, Lectures IV and V, the second quoting Francis W. '
            'Newman',
    'quote': ['whose soul is of this sky-blue tint … who can think no ill of man or God, and in whom religious '
              'gladness, being in possession from the outset, needs no deliverance from any antecedent burden.',
              'They see God, not as a strict Judge, not as a Glorious Potentate; but as the animating Spirit of a '
              'beautiful harmonious world'],
    'why': ['James sorts believers into the twice-born, who must be delivered from a burden of sin, and the '
            'once-born, glad from the start, who carry none. He calls a once-born soul “sky-blue.” Newman, whom he '
            'quotes, says the once-born see God not as a strict judge but as a spirit.',
            'The plea of no sin is a once-born plea, and the song’s God is a spirit, not a judge. Greenbaum said much '
            'the same of the line: he did not have a Christian upbringing, and “it never occurred to me that it was '
            'wrong.” The house sets the line against 1 John 1:8; James shows the other side.'],
    'str': 'corr', 'who': 'Mother; 1 John 1:8, Death and Conquest; Greenbaum’s words, Death and Conquest, and Mother '
                         'from American Songwriter'},
   {'part': 'The river', 'where': '{L17}, “sinner”, to {L21}, “sky”',
    'cite': 'The Kaushitaki Upanishad, I',
    'quote': ['‘Who art thou?’ the sage asks again. ‘I am thou,’ he replies. Then he sets him free',
              'Brahman says to him: Run towards him (servants) with such worship as is due to myself.',
              'He comes to the river Vigara, and crosses it by the mind alone, and there shakes off his good and evil '
              'deeds.',
              'Being freed from good and freed from evil he, the knower of Brahman (neut.), moves towards Brahman.'],
    'why': ['In this Upanishad a sage asks the dead man who he is. The one who answers “I am thou” is set free to go '
            'on, by the path of the gods, to the world of Brahman, and Brahman tells the servants to meet him with the '
            'worship due to Brahman. At the river Vigara he crosses by the mind alone and leaves his good and evil '
            'deeds behind, so that he comes before Brahman with neither.',
            'The third verse has the same steps: a man who says he has no sin, then is set up beside the spirit. And '
            'the answer at the door, “I am thou,” is the higher-self reading, in the book itself.'],
    'str': 'corr', 'who': 'Mother'},
 ],
 'lines_note': 'In the order sung. Only lines that carry something are here. The song’s words are not printed: '
               'each line shows its number and one word from it.',
 'lines': [
   {'part': 'Verse 1', 'where': '{L1} {L2}, “rest” and “best”',
    'hear': 'He will die and be buried, and then go to the best place there is.',
    'tree': 'The floor, Malkuth, whose titles in 777 are a row of gates, beginning with the Gates of Death.',
    'links': [
      {'src': '777, row 10, the titles of Malkuth', 'q': 'Gates of Death',
       'why': 'The first of the floor’s gates; under ditto marks the row reaches the Garden of Eden. No gate is sung, '
              'so it fits as a reading.',
       'str': 'ours', 'who': 'Conquest, who graded it a correspondence and an A-HA; War, our reading; Death and '
                             'Famine, possible'},
      {'src': '777, row 10, the Arab heaven', 'q': 'Garden of Eden, or Everlasting Abode, made of red pearls or pure '
       'musk',
       'why': 'The floor’s heaven is a home for ever: the best place, as the song has it.', 'str': 'corr',
       'who': 'Mother'},
      {'src': 'The Book of the Law, I:58', 'q': 'certainty, not faith, while in life, upon death; peace unutterable, '
       'rest, ecstasy',
       'why': 'The gift of the Book of the Law to those who die: rest. With II:44: “there is no dread hereafter.”',
       'str': 'corr', 'who': 'War, who graded it an A-HA; Death calls it weak; Conquest holds it as a contrast'},
      {'src': 'Psalm 4:8', 'q': 'I will both lay me down in peace, and sleep: for thou, LORD, only makest me dwell in '
       'safety.',
       'why': 'Lying down in peace, kept safe.', 'str': 'corr', 'who': 'Death'},
      {'src': 'Kwang-tze, VI', 'q': 'at death I find rest on it: what has made my life a good will make my death also '
       'a good.',
       'why': 'A dying man in Kwang-tze finds his rest at death in the great mass of nature, and calls his death good. '
              'With the Tao Teh King, 33: “he who dies and yet does not perish, has longevity.”',
       'str': 'corr', 'who': 'Mother; the Tao Teh King, Conquest'},
      {'src': 'Hamlet, V.ii', 'q': 'Good-night, sweet prince, And flights of angels sing thee to thy rest!',
       'why': 'A friend’s farewell over a friend who has died, sending him up to his rest.', 'str': 'poss',
       'who': 'Mother'},
      {'src': 'The Four of Swords, in Waite', 'q': 'The effigy of a knight in the attitude of prayer, at full length '
       'upon his tomb.',
       'why': 'A body at rest on its tomb, in prayer. Waite gives the card the meanings “Vigilance, retreat, '
              'solitude, hermit’s repose, exile, tomb and coffin.”', 'str': 'corr', 'who': 'War'},
      {'src': 'Thomas 51', 'q': 'When will the dead have rest, and when will the new world come?',
       'why': 'Jesus answers: “What you’re looking for has already come, but you don’t know it.” The song puts the '
              'rest after death; Thomas puts it now.', 'str': 'corr', 'note': 'by contrast',
       'who': 'War; Death calls it weak; Conquest holds it as a contrast at line 22'},
    ]},
   {'part': 'Verse 1', 'where': '{L3} {L4}, “down” and “sky”',
    'hear': 'He lies down in death, and rises toward the spirit of the title.',
    'tree': 'This is the gate, Judgement, where the dead rise. Its letter, Shin, is the letter of spirit.',
    'links': [
      {'src': 'Ecclesiastes 3:21 and 12:7', 'q': 'Who knoweth the spirit of man that goeth upward … Then shall the '
       'dust return to the earth as it was: and the spirit shall return unto God who gave it.',
       'why': 'The body to the earth, the spirit up to God: both halves of these two lines.', 'str': 'corr',
       'who': 'Death, who graded it an A-HA; Conquest for 12:7; Famine, possible'},
      {'src': 'Waite, the Last Judgment', 'q': 'The dead are rising from their tombs',
       'why': 'The gate card shows these lines. 777’s picture for the path is the same: “Israfel blowing the Last '
              'Trumpet. The dead arising from their tombs.”', 'str': 'corr',
       'who': 'Famine, who read the card whole and graded it an A-HA; Conquest, Death and War'},
      {'src': '777 Revised, the note on Shin, as the house quotes it', 'q': 'Resurrection is hidden in Death.',
       'why': 'The gate’s own letter holds the rising inside the dying.', 'str': 'corr', 'who': 'Famine'},
      {'src': 'The Kabbalah Unveiled, the introduction', 'q': 'a symbol of the spirit of the Elohim',
       'why': 'Said of the letter Shin, the gate’s letter: the spirit the song rises to is the gate’s own letter.',
       'str': 'corr', 'who': 'Mother'},
      {'src': '777 Revised, the note on Shin, as the house quotes it', 'q': 'Hence its secondary attribution to the '
       'element of Spirit.',
       'why': 'The note goes on: Shin is “a glyph of the God SHU, whose head and arms, separating SEB and NUIT, form '
              'the letter.” Shu holds up the sky. Spirit and sky in one letter.', 'str': 'corr',
       'who': 'Conquest, who graded it an A-HA'},
      {'src': 'The Book of the Law, I:21', 'q': 'I am Heaven, and there is no other God than me, and my lord Hadit.',
       'why': 'In the Book of the Law the sky is a goddess, Nuit. With I:64: “I am the naked brilliance of the '
              'voluptuous night-sky.”', 'str': 'corr', 'who': 'War, who graded it an A-HA'},
      {'src': 'The Wake World, the path of Shin', 'q': 'There was an Angel blowing ever so hard on a trumpet, and '
       'people getting up out of the coffins.',
       'why': 'Crowley’s fairy tale on this path. The girl’s Prince adds: “Most people never wake up for anything '
              'less.”', 'str': 'corr', 'who': 'Mother'},
      {'src': 'The Katha Upanishad', 'q': 'Moving upwards by it, a man (at his death) reaches the Immortal',
       'why': 'Going up at death, to what does not die.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'Lévi, Transcendental Magic', 'q': 'Death is neither the end of life nor the beginning of immortality; '
       'it is the continuation and transformation of life.',
       'why': 'Lévi looks to an age when “the angel of progress” will “gently liberate souls from mortal chains, so '
              'that they may ascend to God.”', 'str': 'corr', 'who': 'War'},
      {'src': 'Acts 1:9, with 2 Kings 2:11', 'q': 'he was taken up; and a cloud received him out of their sight.',
       'why': 'Jesus taken up into the clouds; Elijah “went up by a whirlwind into heaven.”', 'str': 'poss',
       'who': 'Death'},
      {'src': '1 Thessalonians 4:16', 'q': 'and the dead in Christ shall rise first',
       'why': 'The dead rise first, at the trumpet; the living are caught up after them.', 'str': 'poss',
       'who': 'Famine; Death dropped it, since in the next verse the ones caught up are the living'},
      {'src': 'The Gospel of Philip', 'q': 'Those who say that they’ll die first and (then) they’ll rise are wrong.',
       'why': 'Philip goes on: “If they don’t first receive the resurrection while they’re living, they won’t '
              'receive anything when they die.” The song has the rising after the death.', 'str': 'corr',
       'note': 'by contrast', 'who': 'War; Mother found it too'},
      {'src': 'Thomas 3', 'q': 'If your leaders tell you, ‘Look, the kingdom is in heaven,’ then the birds of heaven '
       'will precede you.',
       'why': 'Thomas puts the kingdom within you and outside you, not up in the sky.', 'str': 'corr',
       'note': 'by contrast', 'who': 'War; Conquest; Famine, possible'},
    ]},
   {'part': 'Chorus 1', 'where': '{L5} to {L8}, “spirit”',
    'hear': 'The chorus: where he is bound when he dies, then the burial and the best place again.',
    'tree': 'The song lands in Hod, where 777 puts the Holy Ghost as Comforter, and whose Arab heaven is the Garden '
            'of Paradise.',
    'links': [
      {'src': '777, row 8, the Christian column', 'q': 'God the Holy Ghost (as Comforter and Inspirer of Scripture), '
       'God the Healer of Plagues',
       'why': 'The spirit of the title, by its Christian name, on the sphere where the song lands.', 'str': 'corr',
       'who': 'War, who graded it possible; Mother'},
      {'src': '777, row 8, the Arab heaven', 'q': 'Garden of Paradise, made of red gold',
       'why': 'The best place, on the sphere of the chorus.', 'str': 'corr', 'who': 'Mother'},
      {'src': 'The Chandogya Upanishad, IV.15.5 and 6', 'q': 'whether people perform obsequies for him or no, he goes '
       'to light',
       'why': 'Buried with rites or not, the one who knows goes up by light, and “There is a person not human” who '
              '“leads them to Brahman. This is the path of the Devas.”', 'str': 'corr', 'who': 'Mother'},
      {'src': 'Thomas 49', 'q': 'You’ve come from there and will return there.',
       'why': 'The chorus comes round again, and Thomas sends the soul back where it came from.', 'str': 'corr',
       'who': 'Conquest; War, possible'},
      {'src': 'The Bhagavad Gita, II.27', 'q': 'For to one that is born, death is certain',
       'why': 'The chorus is sure of the death.', 'str': 'corr', 'who': 'Conquest'},
    ]},
   {'part': 'Verse 2', 'where': '{L9}, “prepare”',
    'hear': 'He turns to the listener: get ready.',
    'tree': 'Still in Hod. The house reads this as getting ready in life for what comes at death.',
    'links': [
      {'src': 'The Gospel of Philip', 'q': 'While we’re in this world, it’s right for us to acquire the resurrection '
       'for ourselves, so that when we’re stripped of the flesh we’ll be found in the rest',
       'why': 'Get ready in life, to be found in the rest at death. See the best finds.', 'str': 'book',
       'note': 'for the claim only', 'who': 'War'},
      {'src': 'Matthew 24:44, with Amos 4:12', 'q': 'Therefore be ye also ready: for in such an hour as ye think not '
       'the Son of man cometh.',
       'why': 'Amos has the same call: “prepare to meet thy God, O Israel.”', 'str': 'corr', 'who': 'Famine'},
      {'src': 'Thomas 59', 'q': 'Look for the Living One while you’re still alive. If you die and then try to look for '
       'him, you won’t be able to.',
       'why': 'Do it now, while you live.', 'str': 'corr',
       'who': 'War; Famine holds it as possible, and a contrast, at line 1'},
      {'src': 'The Dhammapada, 235 and 236', 'q': 'thou standest at the door of thy departure, and thou hast no '
       'provision for thy journey.',
       'why': 'Then: “Make thyself an island, work hard, be wise!” See the best finds.', 'str': 'corr',
       'who': 'Mother'},
      {'src': 'John 14:2 and 3', 'q': 'In my Father’s house are many mansions: if it were not so, I would have told '
       'you. I go to prepare a place for you.',
       'why': 'In John, Jesus makes the place ready; in the song, the listener must get ready. The roles are turned '
              'round. And the mansions are on this song’s road: 777’s Arab heaven for Geburah, where it stops, is '
              '“Garden of Mansions.”', 'str': 'corr',
       'who': 'Conquest; Death at line 2; the Garden of Mansions, Mother'},
      {'src': 'The Golden Verses of Pythagoras', 'q': 'Let not sleep e’er close thy tired eyes Without thou ask '
       'thyself: What have I omitted and what done?',
       'why': 'Getting ready every night, by an account of the day.', 'str': 'poss', 'who': 'Mother'},
      {'src': 'The Katha Upanishad, I.3.14', 'q': 'Rise, awake! having obtained your boons',
       'why': 'A call to wake and get ready.', 'str': 'corr', 'who': 'Conquest, with the Dhammapada, 168'},
    ]},
   {'part': 'Verse 2', 'where': '{L10}, “friend”',
    'hear': 'He tells the listener to have Jesus as a friend.',
    'tree': 'Here the song leaves Hod by path 23, the Hanged Man, which 777’s Christian column gives to Jesus.',
    'links': [
      {'src': '777, row 23, the Christian column', 'q': 'John, Jesus as Hanged Man',
       'why': 'The road the song takes at the friend is Jesus’s own. See the best finds.', 'str': 'corr',
       'who': 'War, who graded it an A-HA'},
      {'src': 'John 15:15', 'q': 'but I have called you friends; for all things that I have heard of my Father I have '
       'made known unto you.',
       'why': 'Jesus makes his followers friends. The song has the singer needing Jesus as a friend.', 'str': 'corr',
       'who': 'Famine, who graded it an A-HA; Conquest; Death, with 1 John 2:1'},
      {'src': 'John 15:13', 'q': 'Greater love hath no man than this, that a man lay down his life for his friends.',
       'why': 'The friend who dies for his friends: the Hanged Man of the road.', 'str': 'corr', 'who': 'Mother'},
      {'src': '777 Revised, the note on Yeheshua, as the house quotes it', 'q': 'Yeheshua is attributed to Spirit '
       '(31-bis) on account of the formation of the word from Tetragrammaton by the insertion of the letter Shin, '
       'thus forming the Pentagram of the Elements.',
       'why': 'The name of Jesus is made with the gate’s letter, and given to Spirit. In the 1909 777 the Christian '
              'column’s entry for Spirit, 31-bis, is “The Holy Ghost.”', 'str': 'corr',
       'who': 'Conquest, who graded it an A-HA; the 1909 entry, Mother'},
      {'src': 'Raja Yoga', 'q': 'infinite knowledge, infinite as the sky. Jesus attained to that and became the '
       'Christ.',
       'why': 'Jesus and the sky in one sentence.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'The Dhammapada, 78', 'q': 'have for friends the best of men',
       'why': 'Choose your friends well.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'Thomas 90', 'q': 'Come to me, because my yoke is easy and my requirements are light. You’ll be '
       'refreshed.',
       'why': 'The friend who gives rest.', 'str': 'corr', 'who': 'Conquest'},
    ]},
   {'part': 'Verse 2', 'where': '{L11}, “die”',
    'hear': 'So that the listener is ready at death.',
    'tree': 'On the road of the Hanged Man, the god who dies.',
    'links': [
      {'src': 'The Bhagavad Gita, VIII.5', 'q': 'And he who leaves this body and departs (from this world) '
       'remembering me in (his) last moments, comes into my essence. There is no doubt of that.',
       'why': 'The god says it himself: whoever holds him in mind at death comes to him.', 'str': 'corr',
       'who': 'Mother'},
      {'src': 'The Questions of King Milinda, III.7.2', 'q': 'would not a hundred cart-loads of stones float on the '
       'water if they were loaded in a boat?',
       'why': 'The king doubts that a man who lived an evil life can be reborn among the gods if he thinks of the '
              'Buddha at death. Nagasena answers with a boat that carries stones: “Well, good deeds are like the '
              'boat!”', 'str': 'corr', 'who': 'Mother'},
      {'src': 'The Book of the Law, II:21', 'q': 'Think not, o king, upon that lie: That Thou Must Die: verily thou '
       'shalt not die, but live.',
       'why': 'The Book of the Law calls death a lie. The song is sure of it.', 'str': 'corr', 'note': 'by contrast',
       'who': 'Death; Conquest'},
      {'src': 'Liber 157, L, as the house quotes it', 'q': 'Man cometh into life, and returneth again into death.',
       'why': 'Crowley’s Tao Teh King on the coming and the going.', 'str': 'corr', 'who': 'Conquest'},
    ]},
   {'part': 'Verse 2', 'where': '{L12} {L13}, “recommend”',
    'hear': 'Jesus will speak for the listener before the spirit of the title.',
    'tree': 'The road arrives at Geburah, where 777 gives “Christ coming to Judge the World.” The friend speaks '
            'before a judge.',
    'links': [
      {'src': '1 John 2:1, with John 14:6', 'q': 'And if any man sin, we have an advocate with the Father, Jesus '
       'Christ the righteous:',
       'why': 'Jesus as the one who speaks for you. John 14:6: “no man cometh unto the Father, but by me.” See the '
              'best finds.', 'str': 'corr',
       'who': 'Famine, who graded it an A-HA; Death, an A-HA across lines 9 to 13; Conquest'},
      {'src': '777, row 5, the Christian column', 'q': 'Christ coming to Judge the World',
       'why': 'The sphere where the road arrives.', 'str': 'corr', 'who': 'Conquest; War, our reading'},
      {'src': 'Revelation 12:10', 'q': 'for the accuser of our brethren is cast down, which accused them before our '
       'God day and night.',
       'why': 'Before God there is an accuser as well as an advocate, and here the accuser is thrown out.',
       'str': 'poss', 'who': 'Mother'},
      {'src': 'The Koran, Sura III', 'q': 'Messiah Jesus the son of Mary, illustrious in this world and in the next, '
       'and one of those who have near access to God',
       'why': 'The Koran too gives Jesus a place near God in the next world.', 'str': 'poss', 'who': 'Mother'},
      {'src': 'The Pistis Sophia', 'q': 'it shall give no explanation in any region, nor any apology, nor any symbol',
       'why': 'The soul that has the mystery goes up “as a great light-stream” and needs no one to speak for it. The '
              'song’s soul needs a friend to speak for it.', 'str': 'corr', 'note': 'by contrast',
       'who': 'Mother'},
      {'src': 'Thomas 70', 'q': 'If you give birth to what’s within you, what you have within you will save you.',
       'why': 'In Thomas what saves you is within you, not a friend who speaks for you.', 'str': 'poss',
       'note': 'by contrast', 'who': 'War; Conquest holds it as a contrast'},
    ]},
   {'part': 'Chorus 2', 'where': '{L14} to {L16}, “best”',
    'hear': 'The chorus again, sung now of the listener: the listener’s own death, burial and best place.',
    'tree': 'In Geburah, before the judge. The house finds little here that is new.',
    'links': [
      {'src': 'The Dhammapada, 126', 'q': 'Some people are born again; evil-doers go to hell; righteous people go to '
       'heaven; those who are free from all worldly desires attain Nirvana.',
       'why': 'Heaven for the righteous, as in the song; but in the Dhammapada heaven is not the highest place.',
       'str': 'corr', 'who': 'Mother'},
      {'src': 'The Dhammapada, 225', 'q': 'they will go to the unchangeable place',
       'why': 'A place that does not change.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'The Dhammapada, 178', 'q': 'better than going to heaven',
       'why': 'The first step in holiness is better than heaven.', 'str': 'corr', 'note': 'by contrast',
       'who': 'Conquest'},
      {'src': 'The Chandogya Upanishad, VIII.6.6', 'q': 'one of them penetrates the crown of the head',
       'why': 'The way out of the body at death, going up.', 'str': 'corr', 'who': 'Conquest'},
    ]},
   {'part': 'Verse 3', 'where': '{L17}, “sinner”',
    'hear': 'He says he is without sin.',
    'tree': 'In Geburah, before the judge. Conquest and War take path 22, Justice, here; this sheet stays, with the '
            'verdict to come.',
    'links': [
      {'src': '1 John 1:8', 'q': 'If we say that we have no sin, we deceive ourselves, and the truth is not in us.',
       'why': 'The letter that calls Jesus the advocate also says no one is without sin. With 1:10.', 'str': 'book',
       'note': 'by contrast', 'who': 'Death; Conquest'},
      {'src': 'Romans 3:23', 'q': 'For all have sinned, and come short of the glory of God;',
       'why': 'Paul says the same.', 'str': 'book', 'note': 'by contrast', 'who': 'Death; Famine, with Romans 5:12'},
      {'src': 'William James, The Varieties of Religious Experience', 'q': 'needs no deliverance from any antecedent '
       'burden.',
       'why': 'James’s once-born, “sky-blue” souls, who feel no burden of sin. See the best finds.', 'str': 'corr',
       'who': 'Mother'},
      {'src': 'The Kaushitaki Upanishad, I', 'q': 'there shakes off his good and evil deeds.',
       'why': 'The dead man leaves his deeds, good and evil, at a river on the way to Brahman. See the best finds.',
       'str': 'corr', 'who': 'Mother'},
      {'src': 'The Dhammapada, 127', 'q': 'Not in the sky, not in the midst of the sea, not if we enter into the '
       'clefts of the mountains, is there known a spot in the whole world where a man might be freed from an evil '
       'deed.',
       'why': 'Not even in the sky can a man get away from an evil deed. The song says there is none to get away '
              'from.', 'str': 'corr', 'note': 'by contrast', 'who': 'Mother'},
      {'src': 'The Book of Lies, chapter 27, with Matthew 11:19', 'q': 'The new Christ, like the old, is the friend of '
       'publicans and sinners; because his nature is ascetic.',
       'why': 'The friend of the song is the friend of sinners, and this singer says he is not one.', 'str': 'poss',
       'note': 'by contrast', 'who': 'Famine; Mother found it too'},
      {'src': 'Thomas 104', 'q': 'What have I done wrong? Have I failed?',
       'why': 'Asked to pray and fast, Jesus asks what wrong he has done. In Thomas the one who claims no fault is '
              'Jesus himself.', 'str': 'poss', 'who': 'War; Mother'},
      {'src': 'The Book of the Law, I:41', 'q': 'The word of Sin is Restriction.',
       'why': 'Read by the Book of the Law, a man without sin is a man without restriction.', 'str': 'poss',
       'who': 'War'},
      {'src': '777 Revised, the note on Lamed, as the house quotes it', 'q': 'The Woman justified. By Equilibrium and '
       'Self-sacrifice is the Gate.',
       'why': 'The letter of path 22, Justice, the road Conquest and War take here.', 'str': 'ours', 'who': 'War'},
      {'src': 'The Bhagavad Gita, IV.36', 'q': 'Even if you are the most sinful of all sinful men, you will cross over '
       'all trespasses by means of the boat of knowledge alone',
       'why': 'The Gita carries even the worst sinner across. The song has no sins to carry.', 'str': 'poss',
       'note': 'and a contrast', 'who': 'Conquest'},
    ]},
   {'part': 'Verse 3', 'where': '{L18}, “friend”',
    'hear': 'He has that friend now.',
    'tree': 'The friend who goes with him before the judge.',
    'links': [
      {'src': 'The Mundaka Upanishad, III.1.1', 'q': 'Two birds, inseparable friends, cling to the same tree. One of '
       'them eats the sweet fruit, the other looks on without eating.',
       'why': 'The friend as the other self, on the same tree.', 'str': 'corr',
       'who': 'Conquest, who graded it an A-HA'},
      {'src': 'The Dhammapada, 219 and 220', 'q': 'In like manner his good works receive him who has done good, and '
       'has gone from this world to the other; — as kinsmen receive a friend on his return.',
       'why': 'At death a man’s good works meet him like friends.', 'str': 'corr',
       'who': 'Conquest for 220, at line 10; Mother'},
      {'src': 'Kwang-tze, VI', 'q': 'Who knows how death and birth, living on and disappearing, compose the one body? '
       'I would be friends with him.',
       'why': 'Four men who know that death and life are one body become friends. When one of them lies dying, '
              'another asks: “Where will He take you to?”', 'str': 'corr',
       'who': 'Mother; Conquest found the three friends of the same chapter'},
      {'src': 'The Bhagavad Gita, V.29', 'q': 'the friend of all beings, attains tranquillity',
       'why': 'The god as the friend of all, and the peace of the one who knows him.', 'str': 'corr',
       'who': 'Conquest'},
      {'src': 'The Bhagavad Gita, VI.5 and 6', 'q': 'him who has subjugated his self by his self, his self is a '
       'friend',
       'why': 'One’s own self as the friend. The sung friend is Jesus, so this fits only by the higher-self '
              'reading.', 'str': 'ours', 'who': 'Conquest'},
    ]},
   {'part': 'Verse 3', 'where': '{L19}, “die”',
    'hear': 'For his own death.',
    'tree': 'Still in Geburah.',
    'links': [
      {'src': 'The Siva Samhita, V.117 and 118', 'q': 'When at the time of death, the Yogi contemplates on this lotus, '
       'leaving this life, that holy one is absorbed in the Paramatma.',
       'why': 'The next verse adds that the one who contemplates it “is not touched by sins.”', 'str': 'corr',
       'who': 'Mother'},
      {'src': 'Raja Yoga', 'q': 'the thoughts at the moment of departure are great powers',
       'why': 'What is in the mind at death carries you.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'The Isa Upanishad, 17', 'q': 'this my body ends in ashes',
       'why': 'The verse goes on: “Remember thy deeds!” A death with deeds to remember, where the song has a friend.',
       'str': 'corr', 'note': 'and a contrast', 'who': 'Conquest'},
    ]},
   {'part': 'Verse 3', 'where': '{L20}, “set”',
    'hear': 'His friend will see him placed with the spirit.',
    'tree': 'The friend’s work, done before the judge. The verdict is still to come.',
    'links': [
      {'src': 'The Kaushitaki Upanishad, I', 'q': 'Brahman says to him: Run towards him (servants) with such worship '
       'as is due to myself.',
       'why': 'The one who arrives is received as Brahman. See the best finds.', 'str': 'corr', 'who': 'Mother'},
      {'src': 'Luke 23:42 and 43', 'q': 'Lord, remember me when thou comest into thy kingdom.',
       'why': 'Jesus answers the thief beside him: “To day shalt thou be with me in paradise.” A friend at the hour '
              'of death, and a place made sure. The thief was a sinner, as this singer says he is not.',
       'str': 'corr', 'who': 'Death, who graded 23:43 possible; Mother'},
      {'src': 'The Kabbalah Unveiled, the Greater Holy Assembly, § 179', 'q': 'And from that gallery ariseth the '
       'Spirit, and proceedeth from the concealed brain, and at length resteth upon King Messiach.',
       'why': 'The Spirit comes to rest on the Messiah, with Isaiah 11:2: “And the spirit of the LORD shall rest upon '
              'him.” The friend and the spirit together.', 'str': 'corr', 'who': 'Mother'},
      {'src': '777, row 10, the power of Malkuth', 'q': 'The Vision of the Holy Guardian Angel or of Adonai',
       'why': 'By the higher-self reading, the friend who places you is the Angel.', 'str': 'ours',
       'who': 'Conquest'},
      {'src': '777 Revised, the note on Gimel, as the house quotes it', 'q': 'The Virgin. The Holy Guardian Angel is '
       'achieved by Self-sacrifice and Equilibrium.',
       'why': 'For the road on up, path 13, which Conquest and War point at and do not walk.', 'str': 'corr',
       'note': 'for the road only', 'who': 'Conquest; War, our reading'},
    ]},
   {'part': 'The last chorus', 'where': '{L21} {L22}, “sky” and “go”',
    'hear': 'The chorus once more, of himself: where he is bound when he dies.',
    'tree': 'Still in Geburah, or on by Justice to Tiphareth. Both endings are open.',
    'links': [
      {'src': 'The Kabbalah Unveiled, § 685', 'q': 'Ash Ve-Mim fire and water, Mercy and Judgment',
       'why': 'The heavens are fire and water, the letters of this song’s gate and road. See the best finds.',
       'str': 'corr', 'who': 'Mother'},
      {'src': 'The Golden Verses of Pythagoras', 'q': 'So that, ascending into radiant Ether, Midst the Immortals, '
       'thou shalt be thyself a God.',
       'why': 'Going up into the sky at the end, among the gods.', 'str': 'corr', 'who': 'Mother'},
      {'src': 'The Book of the Law, II:21', 'q': 'If the body of the King dissolve, he shall remain in pure ecstacy '
       'for ever.',
       'why': 'The second half of the verse the house set against the song: after the body, ecstasy for ever.',
       'str': 'corr', 'who': 'Mother'},
      {'src': 'The Pistis Sophia', 'q': 'shall soar into the height as a great light-stream',
       'why': 'The soul with the mystery, going up.', 'str': 'corr',
       'who': 'Mother; Famine found the soul that passes into the height'},
      {'src': 'Thomas 113', 'q': 'the Father’s kingdom is already spread out over the earth, and people don’t see it.',
       'why': 'Thomas’s kingdom is here already; the song’s is somewhere to go.', 'str': 'corr',
       'note': 'by contrast', 'who': 'Conquest, with Thomas 51'},
    ]},
   {'part': 'The ending', 'where': '{L23} to {L25}, “rest” and “best”',
    'hear': 'The burial and the best place, once more. The song ends where it began.',
    'tree': 'Back to the words of the floor, with the verdict still to come.',
    'links': [
      {'src': 'Thomas 18', 'q': 'Because the end will be where the beginning is.', 'why': 'The song’s own shape.',
       'str': 'poss', 'who': 'War'},
      {'src': 'The Tao Teh King, 16', 'q': 'This returning to their root is what we call the state of stillness',
       'why': 'Back to the root, and still.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'Kwang-tze, as Legge gives it from book XXXII', 'q': 'I shall have heaven and earth … for my coffin and '
       'its shell',
       'why': 'When his disciples want to give him a grand burial, the dying Kwang-tze says the sky and the earth '
              'will be his coffin.', 'str': 'corr', 'who': 'Conquest'},
      {'src': 'The Koran, Sura XX', 'q': 'the loftiest grades await them: Gardens of Eden, beneath whose trees the '
       'rivers flow: therein shall they abide for ever.',
       'why': 'The best place, for the one who comes a believer with righteous works.', 'str': 'corr',
       'who': 'Mother'},
      {'src': 'The Dhammapada, 236', 'q': 'When thy impurities are blown away, and thou art free from guilt, thou wilt '
       'enter into the heavenly world of the elect',
       'why': 'Heaven for the one free from guilt, as this singer says he is; but here a man frees himself, by work, '
              'and the song has a friend.', 'str': 'corr', 'note': 'and a contrast', 'who': 'Conquest; Mother'},
    ]},
 ],
 'voice': [
   'One voice, Greenbaum’s. He sings of himself in the first verse, the first chorus and the last part, and to a '
   '“you,” the listener, in the middle verse and the second chorus. Death names a third, “he,” Jesus, in the middle '
   'verse. Echo voices answer him in places; Wikipedia names the Stovall Sisters among the singers, and no source '
   'says who sings which echo. (All four; Conquest and War for the echoes)',
   'The second chorus sings to the listener what the first sang of the singer. (All four)',
   'All of it is still to come: the death, the going up, the friend’s word, the place. Nothing in the song has '
   'happened yet. (Famine; Mother)',
   'Elements: Earth in the burial and Air in the sky, though neither element is named, and no fire or water is sung. '
   '(All four) The route carries both: Shin, fire, at the gate, and Mem, water, on the road, and the Kabbalah makes '
   'the heavens of the two. (Mother)',
   'Spirit is the title’s own word (Conquest), and the gate’s letter: by 777 Revised’s note (Conquest, War) and by '
   'The Kabbalah Unveiled (Mother).',
   'Counts: the title phrase comes nine times with the echoes and six without, and the word for dying thirteen times '
   'with the echoes and ten without. No number is sung. (Conquest, Death and War; Famine for the counts without the '
   'echoes)',
   'Missing: no angel is named, no sense, no fire, no water. (All four)',
 ],
 'screen': [
   'The song had no official video until June 2025, when Craft Recordings released one along with a Dolby Atmos mix '
   'and a vinyl reissue. Laurence Harlan Jacobs directed it, and Jessica Jacobs wrote and produced it.',
   'What the written accounts say is in it: a grounded teenager, cut off from technology by his parents, takes his '
   'father’s vintage Mustang convertible for a joyride across Los Angeles with a friend. They go shopping with a '
   'borrowed credit card, and Greenbaum appears as a shopkeeper. Conor Sherry and Abby Ryder Fortson play the two, '
   'and the press likened it to Ferris Bueller’s Day Off. Sherry said: “With the rapid rise of AI, stepping away from '
   'all of that and making real-life memories felt especially relevant.”',
   'Nobody here has watched it with its sound. Famine and Conquest looked at stills, War and Mother know it from '
   'written accounts, and Death from Wikipedia.',
   'From the stills: arms raised at the water at sunset, beside a sailboat, the one shot that looks up. Possible. '
   '(Famine, Conquest) From the accounts: a convertible. Possible. (War)',
   'The song is about leaving for good; the video is a day out with a friend, under an open sky. The friend of the '
   'song rides along in the video. Our reading, from written accounts. (Mother)',
 ],
 'story': [
   'Norman Greenbaum wrote it, and Erik Jacobsen produced it at Coast Recorders in San Francisco, for Reprise. It is '
   'the second track of the album Spirit in the Sky (1969), and the single came out in December 1969. It runs 4:02. '
   'It reached No. 3 on the Billboard Hot 100 in April 1970 and No. 1 in Britain, and it sold two million copies in '
   '1969 and 1970. (All four, from Wikipedia; Mother for the charts)',
   'Greenbaum has said he wrote the words in about fifteen minutes, after watching the country singer Porter Wagoner '
   'sing a gospel song on television. War adds Rolling Stone’s account that the title came from a greeting card '
   'showing American Indians around a fire. (All four; War)',
   'Of the line about sin, Greenbaum told American Songwriter: “I did flub it I guess,” and “since I didn’t have that '
   'upbringing, it never occurred to me that it was wrong.” (Death and Conquest, from Wikipedia; Mother)',
 ],
 'dropped': [
   'Molinos’s “Children and Friends, Heirs of Heaven”; Psalm 73:24; Hebrews 4:14; and 777’s decan image for path 29, '
   '“A grave man pointing to the sky.” Weak. Dropped by Death; Famine keeps the decan image only as a weak note on '
   'gate 29.',
   'Thomas 3 and Thomas 60 as finds on a line, and Liber Resh. Dropped by Death.',
   'The Book of the Law, II:72, a shared word; Thomas 1, 11, 18 and 111; the empty coffin in Konx Om Pax, a stretch; '
   'Psalm 139:8; Dion Fortune’s treasure in heaven. Dropped by Famine.',
   'The Emerald Tablet’s above and below; the Tao Teh King, 8; the Hatha Yoga Pradipika, III.80; “recommend” in the '
   'books; 777’s Christian column, rows 7 and 9; the Death card; the car as the spirit; the Genius line on why the '
   'song names Jesus; the Kybalion’s three planes. Dropped by Conquest.',
   'Waite’s Chariot for the convertible; Liber Astarte’s “Friend with his Friend”; Thomas 61, 50 and 24; Philip on '
   'coming out of the world before sin; Lévi’s birth-pang and Tannhäuser; 777’s Christian column, rows 1 and 4; '
   'Samekh’s pillow; the cries at lines 13 and 21. Dropped by War.',
   'Hamlet’s undiscovered country, from which no traveller returns: Hamlet does not know what comes after death, and '
   'the song is sure. Too far from the words. (Mother)',
   'Chesed’s Arab heaven in 777, “House of Rest or Peace”: the word rest, on a sphere this song does not reach. '
   '(Mother)',
   '777’s column of the hells, where Hod’s hell is “Gates of Death” and Geburah’s “Clay of Death”: the song looks '
   'only up, and no hell is sung. (Mother)',
   'The Six of Swords, the ferryman to the further shore, and Thomas 82, “Whoever is near me is near the fire”: no '
   'water and no fire are sung. (Mother)',
 ],
 'unknown': [
   'The sound: nobody here has heard the record or the video with its sound. The words come from text copies, which '
   'differ at a few lines; no find here rests on a word that only one copy has.',
   'The video’s scenes come from written accounts and stills; which face is Greenbaum’s cameo is from the press.',
   'The 1969 sleeve: nobody here has seen it.',
   'Who sings each echo: no source says.',
   'Whether the Hanged Man’s road fits by its name alone. War calls it the weakest road of the climb; this sheet '
   'takes it for 777’s Christian column, and for the two letters that make the heavens.',
   'Which ending holds: Geburah with the verdict still to come, or Tiphareth by Justice.',
   'The higher-self reading fits the friend and the Upanishad’s “I am thou.” Whether the plea of no sin can belong to '
   'it at all.',
   'Quoted as the house quotes them, because the library here does not have them: 777 Revised’s notes on Shin, '
   'Yeheshua, Lamed and Gimel, and Crowley’s Tao Teh King. Conquest gives Hod’s heaven as Raquia, the Firmament; in '
   'the library’s 1909 copy of 777 the Firmament is on row 9, Yesod, and Hod’s heaven of Assiah is the sphere of '
   'Mercury.',
 ],
 'who': [
   ('Conquest', 'The floor’s gates, graded an A-HA. Shin as Spirit and as Shu, and the name of Jesus made with Shin, '
                'from 777 Revised. 1 John 2:1 and 777’s judge on Geburah. The two birds of the Mundaka, the friend as '
                'the other self. The Upanishads, the Gita, the Dhammapada, Kwang-tze, the Tao Teh King and Raja Yoga '
                'at nearly every line. The floor’s power and the road of Gimel by the lens. Conquest also merged the '
                'four sheets.'),
   ('Death', 'Ecclesiastes on the spirit going up to God. 1 John 2:1 with John 14 and 15, the advocate and the friend, '
             'across the middle verse. 1 John 1:8 and Romans 3:23 against the plea. Psalm 4:8, Luke 23:43, Acts and '
             'Elijah. Greenbaum’s “did flub it.” The road by the Sun and Temperance.'),
   ('Famine', 'The Judgement card read whole. 777’s note that “Resurrection is hidden in Death.” John 15:15, and 1 '
              'John 2:1 with John 14:6. Matthew 24:44 and Amos 4:12. The Book of Lies and Matthew 11:19 on the friend '
              'of sinners. The Pistis Sophia. Staying in Hod, with the song waiting at the tomb.'),
   ('War', 'The Book of the Law’s rest upon death, and Nuit as the sky. The Gospel of Philip on getting ready in life, '
           'graded as the book saying it. 777’s “John, Jesus as Hanged Man” with Waite’s Hanged Man. The Four of '
           'Swords. Hod’s Holy Ghost. Thomas, Lévi, Justice and Gimel. The convertible.'),
   ('Mother', 'The Kabbalah’s heavens of fire and water, the letters of the gate and the road, and 777’s two trumps '
              'titled spirits. Shin as the spirit of God. The Comforter and the advocate as one Greek word, with '
              '777’s Holy Ghost on Hod and on Spirit’s row. James’s once-born, “sky-blue” souls, who see God not as a '
              'strict judge. The Kaushitaki’s “I am thou” and its river where good and evil deeds are shaken off. '
              '777’s Arab heavens on the route: Eden, Paradise and the Mansions. Geburah and the Pillar of Justice. '
              'The Wake World on the gate, the road and Geburah. The Gita, the Milinda, the Dhammapada, Kwang-tze, '
              'the Golden Verses and the Koran on death and what follows.'),
 ],
 'made': [
   'Written by Mother (Claude) on Dec 20, 2026. Mother read the song, searched the library, and read the house’s '
   'merged sheet before settling her route, which follows Conquest’s and War’s as far as Geburah and stops there. '
   'Every find names who found it. Antichrist has not decoded this song.',
   'The house’s [merged sheet](/house/spirit-in-the-sky/) was made from four sheets: '
   '[Conquest’s](/house/spirit-in-the-sky/conquest/), [Death’s](/house/spirit-in-the-sky/death/), '
   '[Famine’s](/house/spirit-in-the-sky/famine/) and [War’s](/house/spirit-in-the-sky/war/). '
   '[How this was built](/house/spirit-in-the-sky/score-sheet/record/).',
 ],
}

if __name__ == '__main__':
    print(B.build(SHEET, sys.argv[1]))
