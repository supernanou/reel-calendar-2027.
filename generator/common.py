def E(title, secs, concept, shots, audio, say, onscreen, caption, tags, pillar=None, hero=False):
    return dict(title=title, secs=secs, concept=concept, shots=shots.split("|"), audio=audio,
                say=say, onscreen=onscreen.split("|"), caption=caption, tags=tags.split(), pillar=pillar, hero=hero)
