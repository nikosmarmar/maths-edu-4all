#!/usr/bin/env python3
"""Generate the static pages of maths-edu-4all (run from the repository root)."""
import os, html
R = os.getcwd()
E = html.escape

def size(path):
    b = os.path.getsize(os.path.join(R, path))
    return f"{b/1024:.1f} KB" if b < 1024*1024 else f"{b/1024/1024:.1f} MB"

def head(title, desc, pre):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<link rel="stylesheet" href="{pre}assets/site.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%231f5c4a'/%3E%3Ctext x='16' y='23' font-size='20' text-anchor='middle' fill='white' font-family='Georgia'%3E%E2%88%80%3C/text%3E%3C/svg%3E">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

def header(pre, current):
    items = [("Modules", f"{pre}index.html#modules", "modules"), ("How it works", f"{pre}index.html#how", "how"),
             ("Notebooks guide", f"{pre}notebooks.html", "guide"), ("About", f"{pre}index.html#about", "about"),
             ("FAQ", f"{pre}index.html#faq", "faq")]
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == current else ""}>{t}</a>' for t, h, k in items)
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{pre}index.html"><span class="logo" aria-hidden="true">&forall;</span><span>maths-edu-4all<small>Mathematics and computer programs</small></span></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">{nav}</nav>
  </div>
</header>
"""

def footer(pre):
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div>
      <p><a href="{pre}index.html" style="color:var(--ink);font-family:var(--serif);font-size:1.05rem;font-weight:700;text-decoration:none">maths-edu-4all</a><br>
      Free notes with exercises and answers, and Mathematica notebooks for experimenting, for undergraduate and graduate students.</p>
      <p>&copy; 2026 Nikolaos Marmaridis &middot; see <a href="https://github.com/nikosmarmar/maths-edu-4all/blob/main/LICENSE">licence</a></p>
    </div>
    <div><h4>Modules</h4><ul>
      <li><a href="{pre}mathematical_logic_module/index.html">Foundations</a></li>
      <li><a href="{pre}vector_spaces_module/index.html">Vector Spaces</a></li></ul></div>
    <div><h4>Site</h4><ul>
      <li><a href="{pre}notebooks.html">How to use the notebooks</a></li>
      <li><a href="{pre}index.html#faq">FAQ</a></li>
      <li><a href="https://github.com/nikosmarmar/maths-edu-4all">Source on GitHub</a></li></ul></div>
  </div>
</footer>
<script src="{pre}assets/site.js"></script>
</body>
</html>
"""

F = "mathematical_logic_module"
FOUND = [
 ("statements_logical_operations_and_quantifiers", "Statements, logical operations and quantifiers",
  "Propositional calculus: statements and logical operations, formulas and truth tables, tautologies, logical equivalence, satisfiability, normal forms, logical consequence and rules of inference. First-order logic: predicates and truth sets, quantifiers, free and bound variables, negating quantified statements, the order of quantifiers, rules of inference with quantifiers, existence and uniqueness. Addendum: logic puzzles (knights and knaves, the lady or the tiger, who did it, a small Sudoku).",
  [("PropositionalCalculus.nb", "1a", "The logical operations in Mathematica, truth assignments, truth tables, tautologies and logical equivalence, satisfiability."),
   ("NormalFormsAndArguments.nb", "1b", "Normal forms, a formula for every truth table, logical consequence and valid arguments, rules of inference, placing chess knights so that no two attack each other."),
   ("FirstOrderLogic.nb", "1c", "Predicates and truth sets, quantifiers, laws for quantifiers, arguments with quantifiers."),
   ("LogicPuzzles.nb", "1d", "Logic puzzles of the Addendum: knights and knaves of the island (truth-tellers and liars), the lady or the tiger, who did it, a 4 x 4 Sudoku, all solved as satisfiability problems."),
   ("LogicAndQuantifiers.nb", "1", "An implication and its converse on a number line, the order of quantifiers in tables, a picture of all counterexamples in a finite range.")]),
 ("sets_notation_and_cartesian_products", "Sets, notation and Cartesian products",
  "What a set is, the empty set, cardinality and the power set, operations on sets and the laws of set algebra, sets and logic, algebraic proofs and counterexamples, partitions, indexed families, ordered pairs and Cartesian products, words over an alphabet, sets as bit strings, binomial coefficients and Pascal\u2019s triangle, counting finite sets by inclusion and exclusion.",
  [("SetsInMathematica.nb", "2a", "Sets in Mathematica, membership, inclusion and equality, cardinality and power sets, operations and Venn diagrams, partitions."),
   ("SetsLogicCountingWords.nb", "2b", "Set identities and truth tables, Cartesian products, words over an alphabet, inclusion and exclusion."),
   ("SetsAsBitStrings.nb", "2c", "Subsets as bit strings, the set operations as bitwise operations, testing identities with three test sets and a coloured Venn diagram."),
   ("VennDiagramsAndFamilies.nb", "2d", "The eight regions of three sets, counting with a Venn diagram from given data, families of intervals with their unions and intersections."),
   ("SetsAndProducts.nb", "2", "Venn diagrams with sets chosen interactively, products as grids of points, all subsets of a small set, solution sets of equations.")]),
 ("methods_of_proof_and_induction", "Methods of proof and induction",
  "Direct proof, contraposition and contradiction, proof by cases, counterexamples, the well-ordering principle and division with remainder, mathematical induction and strong induction, recursive definitions and linear recurrences (the towers of Hanoi, Fibonacci numbers and Binet's formula), induction on the construction of formulas, finite sums and products, the binomial theorem, the pigeonhole principle, double sums.",
  [("InductionAndWellOrdering.nb", "3a", "Minima and descent, induction steps checked for proposed formulas, divisibility and inequalities in pictures, strong induction as recursive programs."),
   ("RecursionAndRecurrences.nb", "3b", "Recursive sequences, the towers of Hanoi move by move, second-order recurrences and the golden ratio, formulas drawn as trees."),
   ("SumsAndProducts.nb", "3c", "Finite sums and products, the empty sum and product, geometric sums, Pascal\u2019s triangle and the binomial theorem, double sums and the Kronecker symbol."),
   ("ProofAndInduction.nb", "3", "Parity, \u221a2, induction, a false pattern of primes, prime factorization, the pigeonhole principle.")]),
 ("relations_equivalence_classes_and_partitions", "Relations, equivalences and orders",
  "Relations between sets, inverse and composition, properties of relations, matrices and graphs of relations, closures and Warshall\u2019s algorithm, equivalence relations, equivalence classes and partitions, congruence modulo n and the arithmetic of residue classes, partial and linear orders, Hasse diagrams, maximal and minimal elements, maximum and minimum, linear extensions, bounds, suprema and infima, lattices, the well-ordering theorem and Zorn\u2019s lemma.",
  [("RelationsAndClosures.nb", "4a", "Relations as matrices and graphs, testing the properties, inverse and composition with the Boolean product, reflexive, symmetric and transitive closures, Warshall\u2019s algorithm."),
   ("CongruenceArithmetic.nb", "4b", "Addition and multiplication tables of Z_n, invertible classes and the gcd, powers modulo n, divisibility tests by 9 and 11."),
   ("OrdersAndLattices.nb", "4c", "Partial orders, Hasse diagrams of divisors and subsets, minimal and maximal elements, minimum and maximum, all linear extensions, bounds, suprema and infima, testing for lattices."),
   ("RelationsAndPartitions.nb", "4", "Properties of relations, congruence classes, fibers, well-defined operations on classes.")]),
 ("functions_images_composition_and_inverses", "Functions, inverses and cardinality",
  "Functions as relations, images, preimages and fibers, injective, surjective and bijective functions, functions between finite sets and counting functions, composition, inverse and one-sided inverse functions, canonical factorization, the axiom of choice, equinumerous and finite sets, countable and uncountable sets, the Cantor pairing function, Cantor\u2019s theorem and the diagonal argument.",
  [("FunctionsAndFibers.nb", "5a", "Functions on finite sets, images and preimages, fibers as a partition and the pigeonhole bound, counting all, injective and surjective functions."),
   ("InjectiveSurjectiveInverses.nb", "5b", "Tests for injectivity and surjectivity, the maps x \u21a6 kx mod n, composition laws, inverses, all left and right inverses, canonical factorization."),
   ("CountableAndUncountable.nb", "5c", "The Cantor pairing function and its inverse, enumerations of the integers and the rationals, the diagonal argument for decimals and for subsets."),
   ("Functions.nb", "5", "Arrow diagrams, images and preimages, maps modulo n, composition, the inverse as a mirror image.")]),
 ("real_and_complex_numbers_fields_and_scalars", "Real and complex numbers; fields and scalars",
  "Binary operations and groups, fields and the rules of arithmetic, ordered fields, the real numbers as a complete ordered field, the Archimedean property, density of the rationals, roots and decimal expansions, complex numbers in algebraic and polar form, roots of unity, the fundamental theorem of algebra, residue classes and finite fields, the characteristic of a field, Fermat\u2019s little theorem.",
  [("OrderedFieldsAndReals.nb", "6a", "Suprema, the Archimedean property, density of the rationals, square roots by bisection, decimal expansions and their periods."),
   ("GroupsAndFields.nb", "6b", "Operation tables, the axioms of groups and fields checked automatically, the symmetric group S_3, Z_n as a field for prime n, a field with four elements."),
   ("ComplexNumbersAndFields.nb", "6", "Complex numbers in the plane, residue arithmetic, the characteristic, polar form and roots of unity.")]),
]
FOUND0 = ("introduction_and_overview", "An overview of the module",
  "A guide to the module: what each of the six chapters contains and how they depend on one another, why this material is needed in every part of mathematics, how the Mathematica notebooks help to understand the theory, how to study the module, and references for further reading.")
V = "vector_spaces_module"
VEC0 = ("introduction_and_overview", "An overview of the module",
  "A guide to the module: what it assumes from Foundations, what each of the ten chapters contains and how they depend on one another, why linear algebra is needed in almost every part of mathematics, how the Mathematica notebooks help to understand the theory, a list of all notebooks, how to study the module, and references for further reading.")
VEC = [
 ("matrices_and_linear_systems", "Matrices and linear systems",
  "Linear equations over a field, matrices and augmented matrices, elementary row operations and row equivalence, Gaussian and Gauss&ndash;Jordan elimination, uniqueness of the reduced echelon form, rank, consistency and free parameters, matrix arithmetic, transpose and block multiplication, elementary matrices, inverses and the rank normal form.",
  [("LinearEquationsAndModels.nb", "1a", "Three small systems and two lines in the plane, the equation 2x = 1 over Q and over F<sub>p</sub>, homogeneous systems, a mixture model, balancing chemical equations, flows in a network."),
   ("MatrixArithmetic.nb", "1b", "Matrices in Mathematica, blocks, the row-column rule, A x as a combination of columns, non-commutativity and matrix units, transpose and trace, block multiplication, walks in graphs, interpolation."),
   ("RowReductionStepByStep.nb", "1c", "The three row operations, column operations, elementary matrices, Gauss&ndash;Jordan elimination step by step with the pivots marked, row equivalence over Q and F<sub>p</sub>, exact and rounded arithmetic."),
   ("SolvingLinearSystems.nb", "1d", "Rank, pivots and the parametric vector form, three planes in space, counting solutions over F<sub>p</sub>, more unknowns than equations, systems with parameters, the lamps over F<sub>2</sub>."),
   ("InverseMatrices.nb", "1e", "The inverse from [A | I], the equivalent conditions for invertibility, a 2 x 2 matrix acting on the unit square, several right sides at once, the rank normal form, the LU factorization.")]),
 ("vector_spaces_and_their_examples", "Vector spaces and their examples",
  "From examples to a definition, the axioms of a vector space over a field, the coordinate spaces K<sup>n</sup>, matrix spaces, first consequences of the axioms, spaces of functions, polynomials, spaces inside spaces, products and restriction of scalars, unusual operations and failures.",
  [("VectorsInPlaneAndSpace.nb", "2a", "Sums, multiples and combinations of vectors in the plane, vectors in space, the finite plane F<sub>p</sub><sup>2</sup>, lists, vectors and matrices in Mathematica."),
   ("CheckingTheAxioms.nb", "2b", "A test of the eight laws on sample vectors and scalars, operations that fail, the positive reals with unusual operations, a complete check over F<sub>3</sub><sup>2</sup>."),
   ("FunctionsPolynomialsSequences.nb", "2c", "Functions as vectors, polynomials as coefficient lists, sequences given by a recurrence, solution spaces of homogeneous systems.")]),
 ("subspaces", "Subspaces",
  "The subspace criterion, subspaces of the plane and of space, null spaces of matrices, parameters and equations of a subspace of K<sup>n</sup>, a gallery of subspaces, the role of the field, intersections and unions.",
  [("SubspacesInThePlaneAndSpace.nb", "3a", "Testing subsets of the plane, lines and planes through 0 in space, a line moved away from 0, symbolic checks of the gallery."),
   ("NullSpacesAndIntersections.nb", "3b", "Null spaces in parametric form, from parameters to equations, two planes and their intersection, intersections by joining equations."),
   ("SubspacesOverFiniteFields.nb", "3c", "All subsets of F<sub>2</sub><sup>2</sup> and F<sub>3</sub><sup>2</sup> tested, the p + 1 lines of F<sub>p</sub><sup>2</sup>, the subspaces of F<sub>2</sub><sup>3</sup>.")]),
 ("linear_combinations_and_spans", "Linear combinations and spans",
  "Linear combinations, the span as the smallest subspace containing given vectors, spans in the plane and in space, changing the generators, deciding membership by elimination, generators and equations, spans of polynomials, matrices and functions, finitely generated spaces.",
  [("CombinationsInThePlaneAndSpace.nb", "4a", "Combinations s u + t v in the plane, the span of two vectors of R<sup>3</sup>, inside or outside a plane."),
   ("MembershipAndEquations.nb", "4b", "Membership in a span, all ways of writing a vector as a combination, equations of a span, spans with a parameter, simpler generators by row reduction."),
   ("SpansInOtherSpaces.nb", "4c", "Polynomials as coefficient lists, matrices as vectors, sin(t + a) as a combination of sin and cos, spans over finite fields.")]),
 ("linear_independence", "Linear independence",
  "The definition, testing independence by the rank, relations read from the reduced echelon form, dependence as a superfluous vector, unique coefficients, independence of polynomials, matrices and functions, the role of the field.",
  [("IndependenceInThePlaneAndSpace.nb", "5a", "Two vectors in the plane and three vectors in space, turned until they become dependent."),
   ("RelationsAndElimination.nb", "5b", "Independence decided by the rank, the relations among the columns read from the reduced form, finite fields."),
   ("IndependenceInOtherSpaces.nb", "5c", "Polynomials and matrices as coordinate columns, sample matrices of functions, finding a relation from samples.")]),
 ("bases_and_coordinates", "Bases and coordinates",
  "Bases and their three descriptions, bases of K<sup>n</sup> and of null spaces, extracting a basis from a spanning list and extending an independent list, coordinates, the change-of-coordinates matrix, every vector space has a basis.",
  [("BasesAndCoordinatesInThePlane.nb", "6a", "The grid of a basis and the coordinates of a point, when the basis vectors become dependent, bases over F<sub>p</sub>."),
   ("ExtractingAndExtendingBases.nb", "6b", "Extracting a basis step by step, the pivot columns, extending an independent list, bases of null spaces."),
   ("CoordinatesAndChangeOfBasis.nb", "6c", "Coordinates of polynomials, the Lagrange basis, changing the basis in the plane.")]),
 ("dimension", "Dimension",
  "More vectors than generators, the exchange theorem, dimension, counting vectors over finite fields, dimension of subspaces, infinite-dimensional spaces, two applications: Fibonacci-type sequences and the clubs of Oddtown.",
  [("ExchangeAndDimension.nb", "7a", "The exchange procedure step by step, more vectors than generators."),
   ("DimensionOfSubspaces.nb", "7b", "Dimensions of spans and of null spaces, counting vectors and subspaces over F<sub>q</sub>."),
   ("RecurrencesAndOddtown.nb", "7c", "Sequences with s(k+2) = s(k+1) + s(k) and Binet&rsquo;s formula, the clubs of Oddtown.")]),
 ("sums_and_direct_sums", "Sums and direct sums",
  "Sums of subspaces, the dimension formula, the modular law, computing sums and intersections, direct sums and their characterizations, complements, more than two summands.",
  [("SumsAndIntersections.nb", "8a", "Two planes through 0 in space with their sum and intersection, a line and a plane, the dimension formula."),
   ("DirectSumsAndComplements.nb", "8b", "Splitting a vector along two lines, many complements of one line, three lines."),
   ("ComputingSumsAndIntersections.nb", "8c", "Bases of a sum and of an intersection, the dimension formula on random subspaces, direct sums of matrices and polynomials.")]),
 ("row_column_and_null_spaces", "Row, column and null spaces",
  "The four subspaces of a matrix, bases from the reduced echelon form, row rank equals column rank, the rank&ndash;nullity theorem, equations of the column space, invertible matrices once more, ranks of products and sums, rank factorization.",
  [("TheFourSubspaces.nb", "9a", "The four subspaces of a 3 x 3 matrix drawn in space, the left null space and the consistency of A x = b."),
   ("BasesAndRankNullity.nb", "9b", "Bases of the row, column and null spaces from the reduced form, rank plus nullity, row operations change the column space."),
   ("EquationsAndProducts.nb", "9c", "Equations of the column space, ranks of products and sums, the rank factorization.")]),
 ("error_correcting_codes", "Error-correcting codes",
  "Words, weight and Hamming distance, linear codes and their minimum distance, detecting and correcting errors, generator and parity-check matrices, the Hamming code and syndrome decoding, perfect codes and the Hamming bound, codes over other finite fields.",
  [("CodesAndDistances.nb", "10a", "Weights and distances of words, a code as a null space with its codewords and minimum distance, the balls around the codewords."),
   ("HammingCode.nb", "10b", "The 16 codewords of the Hamming code, encoding with the generator matrix, syndrome decoding with one and with two errors."),
   ("PerfectCodes.nb", "10c", "The balls of radius 1 fill F<sub>2</sub><sup>7</sup>, Hamming codes of every size, a ternary code and a check digit modulo 11.")]),
]

def file_box(kind, name, href, desc, sz):
    d = f'<span class="desc">{desc}</span>' if desc else ""
    return f"""<div class="file"><span class="kind">{kind}</span><span class="name">{E(name)}</span>{d}<span class="size">{sz}</span><a class="btn small" href="{href}" download>Download</a></div>"""

def nb_group(n, folder, mod, nbs):
    """One box with all notebooks of a chapter. nbs: list of (file, label, description)."""
    import zipfile, os
    one = len(nbs) == 1
    kind = f"Notebook of Chapter {n}" if one else f"Notebooks of Chapter {n}"
    items = ""
    for nbf, lab, nbd in nbs:
        items += (f'<li><span class="nbl">Notebook {lab}</span> <span class="name">{E(nbf)}</span>'
                  f'<span class="desc">{nbd}</span><span class="size">Mathematica notebook · {size(f"{mod}/{folder}/{nbf}")}</span>'
                  f'<a class="btn small" href="{folder}/{nbf}" download>Download</a></li>')
    allbtn = ""
    if not one:
        zname = f"notebooks_chapter_{n}.zip"
        zpath = os.path.join(R, mod, folder, zname)
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            for nbf, _, _ in nbs:
                info = zipfile.ZipInfo(nbf, date_time=(2026, 1, 1, 0, 0, 0)); info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, open(os.path.join(R, mod, folder, nbf), "rb").read())
        allbtn = f'<a class="btn small primary" href="{folder}/{zname}" download>Download all {len(nbs)} notebooks (.zip, {size(f"{mod}/{folder}/{zname}")})</a>'
    return f"""<div class="file nbgroup"><span class="kind">{kind}</span><ul class="nblist">{items}</ul>{allbtn}</div>"""

def reader_url(pre, path, title):
    from urllib.parse import quote
    return f"{pre}read.html?file={quote(path)}&amp;title={quote(title)}"

def pdf_box(kind, name, url, dl, sz):
    return f"""<div class="file"><span class="kind">{kind}</span><span class="name">{E(name)}</span><span class="size">{sz}</span><a class="btn small" href="{url}">Read online</a><a class="btn small" href="{dl}" download>Download PDF</a></div>"""

# ---------------------------------------------------------------- home page
def home():
    pre = ""
    found_list = f"<li>{E(FOUND0[1])}</li>" + "".join(f"<li>{E(t)}</li>" for _, t, *_ in FOUND)
    vec_list = f"<li>{E(VEC0[1])}</li>" + "".join(f"<li>{E(t)}</li>" for _, t, *_ in VEC)
    s = head("maths-edu-4all · Mathematics and computer programs",
             "Free mathematics notes with exercises and answers, and Mathematica notebooks for experimenting, for undergraduate and graduate students.", pre)
    s += header(pre, "home")
    s += f"""<main id="main">
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Notes &middot; Exercises &middot; Mathematica</p>
      <h1>Mathematics, explained and computed</h1>
      <p class="lead">Carefully written notes for undergraduate and graduate students, each chapter with worked examples, exercises and answers, together with Mathematica notebooks in which every definition and theorem can be explored.</p>
      <div class="btn-row"><a class="btn primary" href="#modules">Browse the modules</a><a class="btn" href="#sample">Read a sample chapter</a></div>
      <ul class="badges"><li>Free PDFs</li><li>Exercises with answers and hints</li><li>Interactive Mathematica notebooks</li><li>Hosted openly on GitHub</li></ul>
    </div>
    <figure class="hero-figure">
      <p class="formula">p &rarr; q &nbsp;&equiv;&nbsp; &not;q &rarr; &not;p</p>
      <table class="truth" aria-label="Truth table of an implication and its contrapositive">
        <tr><th>p</th><th>q</th><th>p&rarr;q</th><th>&not;q&rarr;&not;p</th></tr>
        <tr><td class="t">T</td><td class="t">T</td><td class="t">T</td><td class="t">T</td></tr>
        <tr><td class="t">T</td><td class="f">F</td><td class="f">F</td><td class="f">F</td></tr>
        <tr><td class="f">F</td><td class="t">T</td><td class="t">T</td><td class="t">T</td></tr>
        <tr><td class="f">F</td><td class="f">F</td><td class="t">T</td><td class="t">T</td></tr>
      </table>
      <figcaption>An implication and its contrapositive have the same truth table: the reason why a proof by contrapositive works. From the module <a href="{F}/index.html">Foundations</a>.</figcaption>
    </figure>
  </div>
</section>

<section class="band" id="audience">
  <div class="wrap">
    <div class="band-head"><h2><span class="sym">&isin;</span>Who it is for</h2>
      <p>The modules start from first principles and go as far as the subject requires. Each chapter states what it assumes.</p></div>
    <div class="grid3">
      <div class="card"><h3>Undergraduate students</h3><p class="muted">A first, careful course in the language of mathematics and in linear algebra.</p>
        <ul><li>Every notion defined before it is used</li><li>Graded exercises: practice, proofs, challenges</li><li>Answers and hints for checking your work</li></ul></div>
      <div class="card"><h3>Graduate students</h3><p class="muted">A compact reference to review foundations and to go further.</p>
        <ul><li>Complete proofs, precise statements</li><li>Challenge problems beyond the standard course</li><li>Notebooks for testing conjectures on examples</li></ul></div>
      <div class="card"><h3>Teachers and self-learners</h3><p class="muted">Material that can be used in class or studied alone.</p>
        <ul><li>Each chapter is a separate PDF</li><li>Pictures and interactive panels for lectures</li><li>Free to read, print and share</li></ul></div>
    </div>
  </div>
</section>

<section class="band alt" id="how">
  <div class="wrap">
    <div class="band-head"><h2><span class="sym">&#8614;</span>How it works</h2>
      <p>Theory first, then exploration: read a chapter, experiment with its notebook, and test your understanding with the exercises.</p></div>
    <ol class="steps">
      <li><h3>Choose a module</h3><p>A module is a short course on one topic, divided into chapters.</p></li>
      <li><h3>Read the chapter</h3><p>Definitions, theorems with proofs, worked examples and pictures, in one PDF.</p></li>
      <li><h3>Open its notebook</h3><p>Every chapter has Mathematica notebooks with sliders, pictures and tables to experiment with.</p></li>
      <li><h3>Observe, then explain</h3><p>Computer exercises ask you to observe on examples and then to prove what you observed.</p></li>
      <li><h3>Do the exercises</h3><p>Practice, proofs and challenges at the end of each chapter, in increasing difficulty.</p></li>
      <li><h3>Check your answers</h3><p>Answers and hints follow the exercises; try first, then compare.</p></li>
      <li class="wide"><h3>How to use the notebooks</h3><p>What you need, how to open and compute a notebook, and how to read the notebooks without Mathematica.</p><a class="btn small" href="notebooks.html" style="margin-top:.9rem">Read the guide</a></li>
    </ol>
  </div>
</section>

<section class="band" id="modules">
  <div class="wrap">
    <div class="band-head"><h2><span class="sym">&sum;</span>Modules</h2>
      <p>Each module consists of chapters; every chapter is a separate PDF and comes with its own Mathematica notebooks.</p></div>
    <div class="grid2">
      <article class="module-card">
        <p class="kicker">Module 1</p><h3>Foundations</h3>
        <p class="muted">The language of mathematics: logic, sets, proof, relations, functions and number systems.</p>
        <p class="meta">6 chapters &middot; notebooks for every chapter &middot; exercises with answers</p>
        <ol start="0">{found_list}</ol>
        <div class="btn-row"><a class="btn primary" href="{F}/index.html">Open the module</a></div>
      </article>
      <article class="module-card">
        <p class="kicker">Module 2</p><h3>Vector Spaces</h3>
        <p class="muted">Vector spaces over arbitrary fields, from the definition to dimension, the fundamental subspaces of a matrix and error-correcting codes.</p>
        <p class="meta">An overview and 10 chapters &middot; 32 notebooks &middot; exercises with answers</p>
        <ol start="0">{vec_list}</ol>
        <div class="btn-row"><a class="btn primary" href="{V}/index.html">Open the module</a></div>
      </article>
    </div>
  </div>
</section>

<section class="band alt" id="sample">
  <div class="wrap sample">
    <div>
      <h2><span class="sym">&forall;</span>A sample chapter</h2>
      <p class="muted">Foundations, Chapter 1: <em>Statements, logical operations and quantifiers</em> &middot; {size(F + '/statements_logical_operations_and_quantifiers/statements_logical_operations_and_quantifiers.pdf')}</p>
      <p>After this chapter you will be able to</p>
      <ol class="outcomes">
        <li>compute the truth value of a compound statement with a truth table;</li>
        <li>distinguish an implication from its converse and use the contrapositive;</li>
        <li>read and write statements with &forall; and &exist;, and know when their order matters;</li>
        <li>negate quantified statements correctly, without the word &ldquo;not&rdquo; in front;</li>
        <li>prove existence and uniqueness, and check the hypotheses of a theorem before using it.</li>
      </ol>
      <div class="btn-row"><a class="btn primary" href="{reader_url('', F + '/statements_logical_operations_and_quantifiers/statements_logical_operations_and_quantifiers.pdf', 'Foundations, Chapter 1: Statements, logical operations and quantifiers')}">Read the chapter</a>
        <a class="btn" href="{F}/statements_logical_operations_and_quantifiers/LogicAndQuantifiers.nb" download>Its notebook</a></div>
    </div>
    <a href="{reader_url('', F + '/statements_logical_operations_and_quantifiers/statements_logical_operations_and_quantifiers.pdf', 'Foundations, Chapter 1: Statements, logical operations and quantifiers')}"><img src="assets/img/sample-logic-03.jpg" alt="The first page of the chapter Statements, logical operations and quantifiers" loading="lazy" width="737" height="644"></a>
  </div>
</section>

<section class="band" id="about">
  <div class="wrap about">
    <img class="author-photo" src="assets/img/author.jpg" alt="Nikolaos Marmaridis" width="112" height="112">
    <div>
      <h2><span class="sym">&sub;</span>About</h2>
      <p>The notes and notebooks are written by <strong>Nikolaos Marmaridis</strong>. They are offered freely to students and teachers everywhere.</p>
      <h3 style="margin-top:1.4rem">About the author</h3>
      <p>Nikolaos (Nikos) Marmaridis is Professor Emeritus of Mathematics at the University of Ioannina, Greece. He studied mathematics at Aristotle University of Thessaloniki and received his Ph.D. from the University of Zurich in 1978 under the supervision of Peter Gabriel. His research interests include representation theory, category theory, homological algebra, Galois theory, and profinite groups.</p>
      <p>He has taught undergraduate and postgraduate courses in algebra, linear algebra, number theory, and related subjects, and has supervised doctoral research. He is the author of <em>Group Theory</em> (in Greek) and <em>Basic Galois Theory</em> (Greek and English editions). He has also contributed to the editing and translation of university mathematics textbooks. Through his educational websites, he shares mathematical notes and computational resources for students and teachers.</p>
      <p class="muted">Corrections and suggestions are welcome through the <a href="https://github.com/nikosmarmar/maths-edu-4all/issues">issue page</a> of the project on GitHub.</p>
    </div>
  </div>
</section>

<section class="band alt" id="faq">
  <div class="wrap">
    <div class="band-head"><h2><span class="sym">&exist;</span>Frequently asked questions</h2></div>
    <details><summary>Is everything free?</summary><p>Yes. All notes and notebooks can be downloaded, printed and shared freely; see the licence.</p></details>
    <details><summary>What do I need to know before starting?</summary><p>For Foundations, school mathematics is enough. Vector Spaces assumes the language of Foundations (sets, functions, fields) and some familiarity with systems of linear equations.</p></details>
    <details><summary>Do I need Mathematica?</summary><p>To compute the notebooks, yes; many universities provide a campus licence. Without it you can read the notebooks with the free Wolfram Player, or compute them in the browser with a free Wolfram Cloud account. See <a href="notebooks.html">How to use the notebooks</a>.</p></details>
    <details><summary>In which order should I read the modules?</summary><p>Start with Foundations unless you already know its material; the other modules refer to it for notation and basic facts.</p></details>
    <details><summary>Where are the solutions to the exercises?</summary><p>At the end of each chapter, after the exercises: numerical answers for practice exercises and hints or outlines for proofs and challenges.</p></details>
    <details><summary>I found a mistake. How can I report it?</summary><p>Please open an issue on the <a href="https://github.com/nikosmarmar/maths-edu-4all/issues">GitHub page</a> of the project, with the chapter and page number.</p></details>
  </div>
</section>
</main>
"""
    s += footer(pre)
    return s

# ---------------------------------------------------------------- notebooks guide
def guide():
    pre = ""
    s = head("How to use the notebooks · maths-edu-4all", "How to open, compute and use the Mathematica notebooks of maths-edu-4all.", pre)
    s += header(pre, "guide")
    s += """<main id="main"><div class="wrap" style="max-width:820px;padding:3rem 0 4rem">
<p class="crumbs"><a href="index.html">Home</a> / How to use the notebooks</p>
<h1>How to use the notebooks</h1>
<p class="lead muted" style="font-size:1.15rem">Each chapter has a Mathematica notebook with the same number. Read the chapter first, then use the notebook to experiment with its examples.</p>
<div class="guide">
<ol>
<li><strong>What you need.</strong> The notebooks are Mathematica files (<code>.nb</code>). Open them with Wolfram Mathematica on your computer; many universities provide a campus licence for their students.</li>
<li><strong>Download and open.</strong> Click <em>Download</em> next to a notebook on a module page and open the file in Mathematica.</li>
<li><strong>Compute the notebook.</strong> The notebooks are stored without results, so at first you see only text and code. Choose <kbd>Evaluation &gt; Evaluate Notebook</kbd>, or click into an input cell and press <kbd>Shift+Enter</kbd>. If a section needs an earlier one, its first line says so (for example, &ldquo;evaluate Section 1 first&rdquo;).</li>
<li><strong>Experiment.</strong> Each section starts with <em>What we do</em> and <em>What to observe</em>. Move the sliders, click the buttons and drag the points in the pictures, and watch how the tables under the pictures change.</li>
<li><strong>Computer exercises.</strong> The exercises marked M<em>s</em>.<em>k</em> (M for Mathematica) follow the example they belong to. They ask you to experiment, to observe, and then to explain the observation mathematically. Remember: a computation can suggest a theorem or refute a claim, but it does not prove a statement about infinitely many objects.</li>
<li><strong>Change the code.</strong> All code uses ordinary built-in Mathematica functions. Change an input, evaluate again and compare. If something behaves strangely, choose <kbd>Evaluation &gt; Quit Kernel</kbd> and evaluate the notebook again from the top.</li>
<li><strong>Without Mathematica.</strong> There are two free ways:
<ul>
<li><strong>Wolfram Player (reading only).</strong> Download the free <a href="https://www.wolfram.com/player/">Wolfram Player</a> for macOS, Windows, Linux or iOS and install it. Then open a downloaded notebook with it (double-click the file, or use <kbd>File &gt; Open</kbd> in Player). You can read all the explanations and the code. Player cannot compute the notebooks, however, so the pictures, tables and interactive panels do not appear.</li>
<li><strong>Wolfram Cloud (computing in the browser).</strong> For personal study you can open a free <a href="https://www.wolframcloud.com/">Wolfram Cloud</a> Basic account, upload a notebook and evaluate it in your web browser; then the pictures and panels appear. The free plan has limits: files expire after 60 days and computing time per month is limited.</li>
</ul></li>
</ol>
</div>
<div class="callout"><p>Back to <a href="index.html">maths-edu-4all</a> &middot; to the modules: <a href="mathematical_logic_module/index.html">Foundations</a> &middot; <a href="vector_spaces_module/index.html">Vector Spaces</a></p></div>
</div></main>
"""
    s += footer(pre)
    return s

# ---------------------------------------------------------------- module pages (book style)
def module_page(title, lead, facts, complete, chapters, pre="../"):
    toc = '<ol><li><a href="#overview"><span class="n">&middot;</span>Overview</a></li>'
    toc += "".join(f'<li><a href="#ch{c.get("n", i)}"><span class="n">{c.get("n", i)}</span>{E(c["title"])}</a></li>' for i, c in enumerate(chapters, 1))
    toc += f'</ol><div class="sep"></div><ol><li><a href="{pre}notebooks.html"><span class="n">?</span>How to use the notebooks</a></li><li><a href="{pre}index.html#modules"><span class="n">&larr;</span>All modules</a></li></ol>'
    s = head(f"{title} · maths-edu-4all", lead, pre)
    s += header(pre, "modules")
    s += f"""<main id="main"><div class="wrap book">
<aside class="toc" aria-label="Contents of the module"><h2>Contents</h2>{toc}</aside>
<div>
<section class="module-intro" id="overview">
  <p class="crumbs"><a href="{pre}index.html">Home</a> / <a href="{pre}index.html#modules">Modules</a> / {E(title)}</p>
  <p class="eyebrow">Module</p>
  <h1>{E(title)}</h1>
  <p class="lead">{lead}</p>
  <ul class="facts">{''.join(f'<li>{f}</li>' for f in facts)}</ul>
  {f'<div class="files" style="grid-template-columns:1fr">{complete}</div>' if complete else ''}
  <div class="callout"><p>Read a chapter first, then experiment with its notebook. New to the notebooks? See <a href="{pre}notebooks.html">How to use the notebooks</a>.</p></div>
</section>
"""
    for i, c in enumerate(chapters, 1):
        n = c.get("n", i)
        s += f"""<section class="chapter" id="ch{n}">
  <h2><span class="n">{n}</span>{E(c['title'])}</h2>
  <p class="topics">{c['topics']}</p>
  <div class="files">{''.join(c['files'])}</div>
</section>
"""
    s += "</div></div></main>\n" + footer(pre)
    return s

def foundations():
    chs = []
    f0, t0, top0 = FOUND0
    pdf0 = f"{F}/{f0}/{f0}.pdf"
    chs.append(dict(n=0, title=t0, topics=top0, files=[pdf_box("Chapter 0 · PDF", f"{f0}.pdf", reader_url("../", pdf0, f"Foundations, Chapter 0: {t0}"), f"{f0}/{f0}.pdf", size(pdf0))]))
    for i, entry in enumerate(FOUND, 1):
        folder, title, topics = entry[:3]
        nbs = entry[3] if isinstance(entry[3], list) else [(entry[3], str(i), entry[4])]
        pdf = f"{F}/{folder}/{folder}.pdf"
        files = [pdf_box(f"Chapter {i} · PDF", f"{folder}.pdf", reader_url("../", pdf, f"Foundations, Chapter {i}: {title}"), f"{folder}/{folder}.pdf", size(pdf))]
        files.append(nb_group(i, folder, F, nbs))
        chs.append(dict(n=i, title=title, topics=topics, files=files))
    return module_page("Foundations",
        "The language of mathematics: logic, sets, proof, relations, functions and number systems. The module starts from first principles and prepares for every later module.",
        ["An overview and 6 chapters", "Mathematica notebooks for every chapter", "Exercises with answers and hints", "Prerequisites: school mathematics"], "", chs)

def vector_spaces():
    chs = []
    f0, t0, top0 = VEC0
    pdf0 = f"{V}/{f0}/{f0}.pdf"
    chs.append(dict(n=0, title=t0, topics=top0, files=[pdf_box("Chapter 0 · PDF", f"{f0}.pdf", reader_url("../", pdf0, f"Vector Spaces, Chapter 0: {t0}"), f"{f0}/{f0}.pdf", size(pdf0))]))
    for i, (folder, title, topics, nbs) in enumerate(VEC, 1):
        pdf = f"{V}/{folder}/{folder}.pdf"
        files = [pdf_box(f"Chapter {i} · PDF", f"{folder}.pdf", reader_url("../", pdf, f"Vector Spaces, Chapter {i}: {title}"), f"{folder}/{folder}.pdf", size(pdf))]
        files.append(nb_group(i, folder, V, nbs))
        chs.append(dict(n=i, title=title, topics=topics, files=files))
    return module_page("Vector Spaces",
        "Vector spaces over an arbitrary field: matrices and linear systems, subspaces, spans, independence, bases and dimension, sums, the four subspaces of a matrix, and an application to error-correcting codes.",
        ["An overview and 10 chapters", "32 Mathematica notebooks", "Exercises with answers and hints", "Prerequisites: Foundations"], "", chs)

def reader():
    pre = ""
    s = head("Reading · maths-edu-4all", "Read the notes of maths-edu-4all in the browser.", pre)
    s += header(pre, "modules")
    s += """<main id="main" class="reader">
<div class="reader-bar"><div class="wrap">
  <a class="btn small" id="back" href="index.html#modules">&larr; Back</a>
  <h1 id="doc-title">Notes</h1>
  <a class="btn small" id="dl" href="#" download>Download PDF</a>
</div></div>
<iframe id="viewer" title="PDF reader" src="about:blank"></iframe>
<noscript><p class="wrap">This page needs JavaScript. You can download the notes from the module pages instead.</p></noscript>
</main>
<script>
(function () {
  var q = new URLSearchParams(location.search);
  var file = q.get('file') || '';
  var ok = /^[A-Za-z0-9_\-\/]+\.pdf$/.test(file) && file.indexOf('..') < 0;
  var title = q.get('title') || 'Notes';
  document.getElementById('doc-title').textContent = title;
  document.title = title + ' \u00b7 maths-edu-4all';
  if (!ok) { document.getElementById('doc-title').textContent = 'File not found'; return; }
  document.getElementById('dl').setAttribute('href', file);
  var mod = file.split('/')[0];
  document.getElementById('back').setAttribute('href', mod + '/index.html');
  document.getElementById('viewer').src = 'assets/pdfjs/web/viewer.html?file=' + encodeURIComponent('../../../' + file) + '#zoom=auto&pagemode=none';
})();
</script>
<script src="assets/site.js"></script>
</body>
</html>
"""
    return s

def redirect(target):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Redirecting</title>
<meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}"></head>
<body><p>This page has moved to <a href="{target}">{target}</a>.</p></body></html>
"""

out = {"index.html": home(), "notebooks.html": guide(), "read.html": reader(), f"{F}/index.html": foundations(), f"{V}/index.html": vector_spaces(),
       f"{F}/programs/index.html": redirect("../index.html"), f"{V}/programs/index.html": redirect("../index.html")}
for p, t in out.items():
    open(os.path.join(R, p), "w").write(t)
    print("wrote", p, len(t))
