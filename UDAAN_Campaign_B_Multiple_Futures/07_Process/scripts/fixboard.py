s=open('deck_b.py',encoding='utf8').read()
old_a=s[s.index("    k += [panel(20, 986, 1000, 280), label('Digital Adaptations'"):s.index("    # rationale")]
new_a='''    k += [panel(20, 986, 820, 280), label('Digital Adaptations', 44, 1022, 22),
          card('UDAAN_B_Instagram_Post_1080x1080', 44, 1038, 196, 196, 10), card('UDAAN_B_Instagram_Story_1080x1920', 258, 1038, 110.25, 196, 10), card('UDAAN_B_Digital_Banner_1200x628', 386, 1038, 430, 225, 10),
          text('c', 'Post 1080 × 1080  ·  Story 1080 × 1920', 44, 1256, 18, IM, 'navy'), text('c2', 'Banner 1200 × 628', 386+215, 1256+6, 18, IM, 'navy', just='c')]
'''
s=s.replace(old_a,new_a)
old_r=s[s.index("    # rationale"):s.index("    return dict(name='B_06_Campaign_Board'")]
new_r='''    # rationale
    k += [panel(860, 986, 1040, 280), text('h', 'Creative Rationale', 884, 1022, 22, MXB, 'navy', -10), text('s', "(Art Director's Perspective)", 884+tw('Creative Rationale', MXB, 22, -10)+10, 1022, 18, IR, 'navy')]
    short = ['One student, many paths: each strip is a different future.', 'Students see themselves; parents see a guided plan.',
             'Six colours, two typefaces, one collage system, templates.', 'Student films, career quiz, motion, regional languages.']
    for i, ((ic, q, a), sh) in enumerate(zip(ROWS, short)):
        yy = 1060+i*50
        assert tw(sh, IR, 18) < 1880-1268, sh
        k += [path('disc', ell(904, yy, 19), 'lilac'), ic(904-13, yy-13, .26, 'purple', 2.2), text('q', q, 936, yy+6, 18, ISB, 'navy'), text('a', sh, 1268, yy+6, 18, IR, 'navy')]
'''
s=s.replace(old_r,new_r)
open('deck_b.py','w',encoding='utf8',newline='\n').write(s)
