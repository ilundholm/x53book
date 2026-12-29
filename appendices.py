"""Writes two appendices from data, so they can't drift from the book:

    source/appendix-praxis-map.ptx     each of our 27 Praxis 5003 topics -> what to know, and the sections that teach it (from outline.py)
    source/appendix-instructors.ptx    materials, launches, minutes and what to listen for (from instructors.py)

build.py runs this first. `python appendices.py` runs it alone, and says which drafted sections have no instructor entry yet.
"""
from xml.sax.saxutils import escape
from instructors import G
from outline import BOOK, HERE

AREAS = [('NO', 'Numbers and Operations', 'about 20 of the 50 questions'), ('AT', 'Algebraic Thinking', 'about 15 of the 50 questions'),
         ('GM', 'Geometry and Measurement', 'with data and chance, about 15 of the 50 questions'), ('DSP', 'Data, Statistics and Probability', 'counted with geometry')]
# our own names and descriptions for the topics in outline.py
TOPICS = {
    'NO1': ('Place value', 'Say what each digit is worth, move up and down by tens, write numbers in standard, word and expanded form, and round to any place.'),
    'NO2': ('Stories for the four operations', 'Match a story to an operation, tell the kinds of stories apart, solve problems with more than one step, and use inverse operations.'),
    'NO3': ('Algorithms and strategies', 'Follow standard and unusual methods, and explain why they work.'),
    'NO4': ('What fractions mean', 'Read a fraction as part of a whole, as a point on a number line and as a quotient. Keep track of the whole.'),
    'NO5': ('Properties and order of operations', 'Name and use the commutative, associative and distributive properties, and evaluate expressions in the right order.'),
    'NO6': ('Pictures of operations', 'Read and choose models: arrays, area models, strips, number lines, blocks and chips.'),
    'NO7': ('Comparing and converting', 'Put fractions, decimals, percents and negative numbers in order, and move between their names.'),
    'NO8': ('Ratios, rates and percents', 'Write ratios, find unit rates, solve proportions, and work with percent increase and decrease.'),
    'NO9': ('Primes, factors and multiples', 'Factor numbers into primes, and find and use the GCF and LCM.'),
    'NO10': ('Estimating and judging answers', 'Estimate, do mental math, and decide whether an answer is reasonable.'),
    'AT1': ('The vocabulary of algebra', 'Tell an expression from an equation, and use words such as term, factor, coefficient and variable correctly.'),
    'AT2': ('Working with expressions', 'Evaluate, combine like terms, use the distributive property, and decide whether two expressions are equivalent.'),
    'AT3': ('From words to symbols', 'Write expressions, equations and formulas for a story, and say what each letter stands for.'),
    'AT4': ('Equations and inequalities', 'Solve them, check the solutions, graph them on a number line, and explain what they mean in a story.'),
    'AT5': ('Linear relationships', 'Recognize a constant rate in a table, a graph or an equation, and move among the three.'),
    'AT6': ('Patterns and functions', 'Continue a pattern, find its rule, and tell which rules are functions.'),
    'GM1': ('Lines and angles', 'Name lines, rays, segments and angles, and find missing angles.'),
    'GM2': ('Classifying and composing shapes', 'Use definitions to sort shapes, and build and take apart figures.'),
    'GM3': ('Nets, surface area and volume', 'Match a solid to its net, and find how much fills it and how much covers it.'),
    'GM4': ('Perimeter and area', 'Find both, tell them apart, and predict what happens to them when a shape changes.'),
    'GM5': ('The coordinate plane', 'Plot and read points, and find distances along the grid.'),
    'GM6': ('Measurement, time and money', 'Choose units, convert them, and solve problems with time and money.'),
    'DSP1': ('Statistical questions', 'Tell which questions need data, and describe the center, spread and shape of the answers.'),
    'DSP2': ('Mean, median, mode and range', 'Find them, explain them, and predict what a new value does to them.'),
    'DSP3': ('Reading displays', 'Answer questions from bar graphs, line plots, histograms, box plots, scatterplots and other pictures of data.'),
    'DSP4': ('Choosing displays', 'Pick a display that fits the data and the question, and spot one that misleads.'),
    'DSP5': ('Probability', 'List outcomes, find probabilities from 0 to 1, and interpret them.'),
}
XML = '<?xml version="1.0" encoding="UTF-8"?>\n<!-- written by appendices.py: edit instructors.py, outline.py or appendices.py, not this file -->\n'


def link(s):
    return f'<xref ref="{s["id"]}" text="title"/>'


def praxis():
    out = [XML + '<appendix xml:id="appendix-praxis-map">\n  <title>Praxis Map</title>\n  <introduction>\n'
           '    <p>Many states, including Tennessee, use an elementary mathematics test from the Praxis series. When we wrote this book, the most common one was test 5003, and a newer test, 8003, was '
           'being phased in. Check your own state\'s requirements on the ETS website before you register, because they change.</p>\n'
           '    <p>We sorted the content of 5003 into 27 topics. The names and the sorting are ours, not ETS\'s. Each one below tells you what to be able to do and where to practice it. '
           'If you missed questions on a topic, begin with its first section.</p>\n  </introduction>\n']
    for key, title, weight in AREAS:
        out.append(f'  <section xml:id="praxis-map-{key.lower()}">\n    <title>{title}</title>\n    <p>On the test: {weight}.</p>\n    <p><dl width="medium">\n')
        for t, (name, know) in TOPICS.items():
            if t.rstrip('0123456789') == key:
                secs = [link(s) for ch in BOOK for s in ch['sections'] if t in s['t5003']]
                out.append(f'      <li><title>{name}</title><p>{know}</p><p>See {"; ".join(secs)}</p></li>\n')
        out.append('    </dl></p>\n  </section>\n')
    out.append('</appendix>\n')
    return ''.join(out)


def instructors():
    front = (HERE / 'source' / 'instructors-front.xml').read_text(encoding='utf-8')
    out = [XML + '<appendix xml:id="appendix-instructors">\n  <title>For Instructors</title>\n' + front]
    missing = []
    for ch in BOOK:
        rows = []
        for s in ch['sections'] + [dict(ch['boss'], slug=f"boss-{ch['n']:02d}")]:
            if not s['drafted']:
                continue
            g = G.get(s['slug'])
            if not g:
                missing.append(s['slug'])
                continue
            rows.append(f'      <li><title>{escape(s["title"]) if "title" in s else "Boss Level"}</title>\n'
                        f'        <p>{g["minutes"]} minutes. <em>Bring:</em> {g["bring"]}</p>\n        <p><em>Launch:</em> {g["launch"]}</p>\n        <p><em>Listen for:</em> {g["listen"]}</p></li>\n')
        if rows:
            out.append(f'  <section xml:id="instructors-{ch["n"]:02d}">\n    <title>{escape(ch["title"])}</title>\n    <p><dl width="medium">\n' + ''.join(rows) + '    </dl></p>\n  </section>\n')
    out.append('</appendix>\n')
    return ''.join(out), missing


def main():
    used = {t for ch in BOOK for s in ch['sections'] for t in s['t5003']}
    assert used == set(TOPICS), used ^ set(TOPICS)
    known = {s['slug'] for ch in BOOK for s in ch['sections']} | {f"boss-{ch['n']:02d}" for ch in BOOK}
    assert set(G) <= known, set(G) - known
    text, missing = instructors()
    for name, t in (('appendix-praxis-map.ptx', praxis()), ('appendix-instructors.ptx', text)):
        path = HERE / 'source' / name
        if not path.exists() or path.read_text(encoding='utf-8') != t:      # leave it alone if nothing changed: other builds may be reading it
            path.write_text(t, encoding='utf-8', newline='\n')
    if missing:
        print('no instructor entry yet:', ', '.join(missing))
    return missing


if __name__ == '__main__':
    main()
