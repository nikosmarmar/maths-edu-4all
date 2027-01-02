#!/usr/bin/env python3
"""Generate the static pages of maths-edu-4all (run from the repository root).

The lists FOUND0/FOUND (Foundations), VEC0/VEC (Vector Spaces) and LT0/LT (Linear Transformations) hold the chapters and notebooks.
Design: deep green bands, warm brown numbers, system serif and sans fonts (assets/site.css)."""
import os, html, json, zipfile
from urllib.parse import quote
R = os.getcwd()
E = html.escape

def size(path):
    b = os.path.getsize(os.path.join(R, path))
    return f"{b/1024:.0f} KB" if b < 1024*1024 else f"{b/1024/1024:.1f} MB"

F = "mathematical_logic_module"
FOUND = [
 ("statements_logical_operations_and_quantifiers", "Statements, logical operations and quantifiers",
  "Propositional calculus: statements and logical operations, formulas and truth tables, tautologies, logical equivalence, satisfiability, normal forms, logical consequence and rules of inference. First-order logic: predicates and truth sets, quantifiers, free and bound variables, negating quantified statements, the order of quantifiers, rules of inference with quantifiers, existence and uniqueness. Addendum: logic puzzles (knights and knaves, the lady or the tiger, who did it, a small Sudoku).",
  [("PropositionalCalculus.nb", "1a", "The logical operations in Mathematica, truth assignments, truth tables, tautologies and logical equivalence, satisfiability."),
   ("NormalFormsAndArguments.nb", "1b", "Normal forms, a formula for every truth table, logical consequence and valid arguments, rules of inference, placing chess knights so that no two attack each other."),
   ("FirstOrderLogic.nb", "1c", "Predicates and truth sets, quantifiers, laws for quantifiers, arguments with quantifiers."),
   ("LogicPuzzles.nb", "1d", "Logic puzzles of the Addendum: knights and knaves of the island (truth-tellers and liars), the lady or the tiger, who did it, a 4 x 4 Sudoku, all solved as satisfiability problems."),
   ("LogicAndQuantifiers.nb", "1e", "An implication and its converse on a number line, the order of quantifiers in tables, a picture of all counterexamples in a finite range.")]),
 ("sets_notation_and_cartesian_products", "Sets, notation and Cartesian products",
  "What a set is, the empty set, cardinality and the power set, operations on sets and the laws of set algebra, sets and logic, algebraic proofs and counterexamples, partitions, indexed families, ordered pairs and Cartesian products, words over an alphabet, sets as bit strings, binomial coefficients and Pascal\u2019s triangle, counting finite sets by inclusion and exclusion.",
  [("SetsInMathematica.nb", "2a", "Sets in Mathematica, membership, inclusion and equality, cardinality and power sets, operations and Venn diagrams, partitions."),
   ("SetsLogicCountingWords.nb", "2b", "Set identities and truth tables, Cartesian products, words over an alphabet, inclusion and exclusion."),
   ("SetsAsBitStrings.nb", "2c", "Subsets as bit strings, the set operations as bitwise operations, testing identities with three test sets and a coloured Venn diagram."),
   ("VennDiagramsAndFamilies.nb", "2d", "The eight regions of three sets, counting with a Venn diagram from given data, families of intervals with their unions and intersections."),
   ("SetsAndProducts.nb", "2e", "Venn diagrams with sets chosen interactively, products as grids of points, all subsets of a small set, solution sets of equations.")]),
 ("methods_of_proof_and_induction", "Methods of proof and induction",
  "Direct proof, contraposition and contradiction, proof by cases, counterexamples, the well-ordering principle and division with remainder, mathematical induction and strong induction, recursive definitions and linear recurrences (the towers of Hanoi, Fibonacci numbers and Binet's formula), induction on the construction of formulas, finite sums and products, the binomial theorem, the pigeonhole principle, double sums.",
  [("InductionAndWellOrdering.nb", "3a", "Minima and descent, induction steps checked for proposed formulas, divisibility and inequalities in pictures, strong induction as recursive programs."),
   ("RecursionAndRecurrences.nb", "3b", "Recursive sequences, the towers of Hanoi move by move, second-order recurrences and the golden ratio, formulas drawn as trees."),
   ("SumsAndProducts.nb", "3c", "Finite sums and products, the empty sum and product, geometric sums, Pascal\u2019s triangle and the binomial theorem, double sums and the Kronecker symbol."),
   ("ProofAndInduction.nb", "3d", "Parity, \u221a2, induction, a false pattern of primes, prime factorization, the pigeonhole principle.")]),
 ("relations_equivalence_classes_and_partitions", "Relations, equivalences and orders",
  "Relations between sets, inverse and composition, properties of relations, matrices and graphs of relations, closures and Warshall\u2019s algorithm, equivalence relations, equivalence classes and partitions, congruence modulo n and the arithmetic of residue classes, partial and linear orders, Hasse diagrams, maximal and minimal elements, maximum and minimum, linear extensions, bounds, suprema and infima, lattices, the well-ordering theorem and Zorn\u2019s lemma.",
  [("RelationsAndClosures.nb", "4a", "Relations as matrices and graphs, testing the properties, inverse and composition with the Boolean product, reflexive, symmetric and transitive closures, Warshall\u2019s algorithm."),
   ("CongruenceArithmetic.nb", "4b", "Addition and multiplication tables of Z_n, invertible classes and the gcd, powers modulo n, divisibility tests by 9 and 11."),
   ("OrdersAndLattices.nb", "4c", "Partial orders, Hasse diagrams of divisors and subsets, minimal and maximal elements, minimum and maximum, all linear extensions, bounds, suprema and infima, testing for lattices."),
   ("RelationsAndPartitions.nb", "4d", "Properties of relations, congruence classes, fibers, well-defined operations on classes.")]),
 ("functions_images_composition_and_inverses", "Functions, inverses and cardinality",
  "Functions as relations, images, preimages and fibers, injective, surjective and bijective functions, functions between finite sets and counting functions, composition, inverse and one-sided inverse functions, canonical factorization, the axiom of choice, equinumerous and finite sets, countable and uncountable sets, the Cantor pairing function, Cantor\u2019s theorem and the diagonal argument.",
  [("FunctionsAndFibers.nb", "5a", "Functions on finite sets, images and preimages, fibers as a partition and the pigeonhole bound, counting all, injective and surjective functions."),
   ("InjectiveSurjectiveInverses.nb", "5b", "Tests for injectivity and surjectivity, the maps x \u21a6 kx mod n, composition laws, inverses, all left and right inverses, canonical factorization."),
   ("CountableAndUncountable.nb", "5c", "The Cantor pairing function and its inverse, enumerations of the integers and the rationals, the diagonal argument for decimals and for subsets."),
   ("Functions.nb", "5d", "Arrow diagrams, images and preimages, maps modulo n, composition, the inverse as a mirror image.")]),
 ("real_and_complex_numbers_fields_and_scalars", "Real and complex numbers; fields and scalars",
  "Binary operations and groups, fields and the rules of arithmetic, ordered fields, the real numbers as a complete ordered field, the Archimedean property, density of the rationals, roots and decimal expansions, complex numbers in algebraic and polar form, roots of unity, the fundamental theorem of algebra, residue classes and finite fields, the characteristic of a field, Fermat\u2019s little theorem.",
  [("OrderedFieldsAndReals.nb", "6a", "Suprema, the Archimedean property, density of the rationals, square roots by bisection, decimal expansions and their periods."),
   ("GroupsAndFields.nb", "6b", "Operation tables, the axioms of groups and fields checked automatically, the symmetric group S_3, Z_n as a field for prime n, a field with four elements."),
   ("ComplexNumbersAndFields.nb", "6c", "Complex numbers in the plane, residue arithmetic, the characteristic, polar form and roots of unity.")]),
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


# ---------------------------------------------------------------- modules
L = "linear_transformations_module"
LT0 = ("introduction_and_overview", "An overview of the module",
  "A guide to the module: what it assumes from Vector Spaces and Foundations, the three ideas of the module, what each of the six chapters contains and how they depend on one another, why linear maps matter, how the Mathematica notebooks help to understand the theory, a list of all notebooks, how to study the module, and references for further reading.")
LT = [
 ("linear_maps_and_their_examples", "Linear maps and their examples",
  "Linear maps, the spaces Hom and End, first consequences, the standard matrix of a map between coordinate spaces, five maps of the plane (scaling, reflections, shear, projection, rotation), a gallery of linear maps on polynomials, matrices, functions and sequences, images of subspaces and spans, composites and restrictions.",
  [("LinearMapsOfThePlane.nb", "1a", "A linear map of the plane acting on a grid and a figure, the unit square and its image, a map that is not linear bends the grid."),
   ("TestingLinearity.nb", "1b", "Testing the two conditions on random vectors, the standard matrix of a map, polynomials and matrices."),
   ("LinearMapsInOtherSpaces.nb", "1c", "Images of lines and planes, composites and products of standard matrices, the field matters.")]),
 ("maps_prescribed_on_bases_and_generators", "Maps prescribed on bases and generators",
  "Agreement on a spanning family, extension from a basis (also infinite), linear maps as lists of images, counting linear maps over a finite field, bijective maps and bases, the matrix A = WB<sup>&minus;1</sup> of a prescription, values on independent vectors, the compatibility condition and its test with null spaces, Lagrange interpolation, extension from a subspace.",
  [("PrescribingMaps.nb", "2a", "Moving the images of a basis, two ways to the same matrix."),
   ("CompatibleValues.nb", "2b", "A compatibility tester, all maps with two prescribed values, counting maps over F<sub>2</sub>."),
   ("MapsOnPolynomials.nb", "2c", "Maps defined on the monomials, Lagrange interpolation, all extensions of a map from a line.")]),
 ("kernels_images_and_the_rank_nullity_theorem", "Kernels, images and the rank\u2013nullity theorem",
  "Kernel, image and fibers, matrix maps and elimination, fibers as translates of the kernel, the injectivity test, rank and nullity, the rank&ndash;nullity theorem and its consequences, interpolation and roots of polynomials, fibers over a finite field, preimages of subspaces, the rank of a composite, invariant subspaces and the kernels and images of powers.",
  [("KernelAndImage.nb", "3a", "Kernel and image of a matrix map of R<sup>3</sup>, kernels and images through coefficients."),
   ("FibersOfLinearMaps.nb", "3b", "The fibers of a map of space onto the plane, solution sets as a particular solution plus the kernel, the fibers of a map over F<sub>2</sub>."),
   ("RankAndNullity.nb", "3c", "Kernel dimension and rank of random matrices, a basis of the image from an extended basis of the kernel."),
   ("InterpolationAndRoots.nb", "3d", "The unique interpolating polynomial, roots and polynomial functions over a finite field."),
   ("CompositesAndCounting.nb", "3e", "The rank of a composite, sizes of fibers over finite fields."),
   ("SubspacesUnderMaps.nb", "3f", "Images and preimages of lines, kernels and images of powers, invariant lines of maps of the plane.")]),
 ("matrices_relative_to_ordered_bases", "Matrices relative to ordered bases",
  "The coordinate map, the matrix of a linear map relative to ordered bases and how it computes the map, matrices of maps on polynomials and matrices, the bijection between maps and matrices, kernel, image and rank from a matrix, projections and reflections along a complement, the rank normal form of a linear map, invariant subspaces and block triangular matrices.",
  [("CoordinatesAndMatrices.nb", "4a", "Coordinates in a basis of the plane, the matrix of a map of the plane relative to a basis, matrices of maps of polynomials relative to several bases."),
   ("MatricesOfMaps.nb", "4b", "Kernel and image computed from a matrix, one matrix for several maps, all linear maps of P<sub>1</sub>(F<sub>2</sub>)."),
   ("ChoosingGoodBases.nb", "4c", "Projections and reflections of space, bases that give the rank normal form, invariant subspaces and block triangular matrices.")]),
 ("composition_inverses_and_change_of_basis", "Composition, inverses and change of basis",
  "The vector space of linear maps and its dimension, the matrix of a composite and the rule of matrix multiplication, powers of an operator, isomorphisms and classification by dimension, isomorphisms and invertible matrices, change-of-coordinates matrices, the change-of-basis theorem, equivalent matrices, similar matrices and their invariants, the trace of an operator.",
  [("SpaceOfMaps.nb", "5a", "Sums and scalar multiples of maps of the plane, a map as a combination of the four basic maps."),
   ("CompositesAndProducts.nb", "5b", "Composites of maps of the plane in both orders, rotations and the addition formulas, differentiation, multiplication by x and powers."),
   ("InversesAndIsomorphisms.nb", "5c", "A map of the plane and its inverse, inverses of maps of polynomials, the inverse Vandermonde matrix and the Lagrange polynomials."),
   ("ChangeOfBasis.nb", "5d", "Two bases of the plane and the change of coordinates, the matrix of a map of the plane in a chosen basis, powers through a good basis."),
   ("SimilarMatrices.nb", "5e", "One operator and many matrices, equivalent matrices and the normal form PAQ = N<sub>r</sub>, similarity classes of 2&times;2 matrices over F<sub>2</sub>.")]),
 ("quotient_spaces_and_the_isomorphism_theorems", "Quotient spaces and the isomorphism theorems",
  "Congruence modulo a subspace and cosets, the quotient space and its dimension, complements and quotients, factoring a map through a quotient, the first isomorphism theorem, the second isomorphism theorem and the dimension of a sum, the subspaces of a quotient, the third isomorphism theorem, induced operators and the blocks of a block triangular matrix, infinite dimension.",
  [("CosetsAndQuotients.nb", "6a", "Cosets of a line in the plane and their sum, cosets of a line in space, all cosets of a subspace of F<sub>2</sub><sup>n</sup>."),
   ("FirstIsomorphismTheorem.nb", "6b", "Fibers of a map from space to the plane, the factorization T = &iota; &compfn; T&#772; &compfn; &pi;, quotients of polynomial spaces."),
   ("SecondAndThirdIsomorphismTheorems.nb", "6c", "A plane and a line (the second isomorphism theorem), dividing in two steps (the third isomorphism theorem)."),
   ("InducedOperators.nb", "6d", "Cosets of an invariant line and their images, the blocks F, G, H for two completions of a basis.")]),
]

def nb_list(entry, i):
    """Notebooks of a chapter as a list of (file, label, description)."""
    return entry[3] if isinstance(entry[3], list) else [(entry[3], str(i), entry[4])]

MODS = [
    dict(key="foundations", folder=F, name="Foundations", num=1, ov=FOUND0, ch=FOUND,
         lead="The language of mathematics: logic, sets, proof, relations, functions and number systems. The module starts from first principles and prepares for every later module.",
         short="The language of mathematics: logic, sets, proof, relations, functions and number systems.",
         before="School mathematics"),
    dict(key="vector_spaces", folder=V, name="Vector Spaces", num=2, ov=VEC0, ch=VEC,
         lead="Vector spaces over an arbitrary field: matrices and linear systems, subspaces, spans, independence, bases and dimension, sums, the four subspaces of a matrix, and an application to error-correcting codes.",
         short="Vector spaces over an arbitrary field, from matrices and linear systems to dimension, the four subspaces of a matrix and error-correcting codes.",
         before="Foundations"),
    dict(key="linear_transformations", folder=L, name="Linear Transformations", num=3, ov=LT0, ch=LT,
         lead="Linear maps between vector spaces: examples, maps prescribed on bases, kernels and images with the rank&ndash;nullity theorem, matrices relative to ordered bases, composition, inverses and change of basis, similarity, and quotient spaces with the isomorphism theorems.",
         short="Linear maps and their matrices: kernels and images, rank&ndash;nullity, composition and inverses, change of basis and similarity, quotient spaces and the isomorphism theorems.",
         before="Vector Spaces"),
]
for m in MODS:
    m["chapters"] = [(0, m["ov"][0], m["ov"][1], m["ov"][2], [])] + \
        [(i, e[0], e[1], e[2], nb_list(e, i)) for i, e in enumerate(m["ch"], 1)]
    m["nbs"] = sum(len(c[4]) for c in m["chapters"])

def pdf_path(m, folder):
    return f"{m['folder']}/{folder}/{folder}.pdf"

def reader_url(pre, path, title):
    return f"{pre}read.html?file={quote(path)}&amp;title={quote(title)}"

def make_zip(m, n, folder, nbs):
    zname = f"notebooks_chapter_{n}.zip"
    zpath = os.path.join(R, m["folder"], folder, zname)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for nbf, _, _ in nbs:
            info = zipfile.ZipInfo(nbf, date_time=(2026, 1, 1, 0, 0, 0)); info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, open(os.path.join(R, m["folder"], folder, nbf), "rb").read())
    return zname

# ---------------------------------------------------------------- frame
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%231f5c4a'/%3E%3Ctext x='16' y='23' font-size='20' text-anchor='middle' fill='white' font-family='Georgia'%3E%E2%88%80%3C/text%3E%3C/svg%3E"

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
<link rel="icon" href="{ICON}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

def header(pre, current):
    items = [("Modules", f"{pre}index.html#modules", "modules"), ("How it works", f"{pre}index.html#how", "how"),
             ("Notebooks guide", f"{pre}notebooks.html", "guide"), ("About", f"{pre}index.html#about", "about"),
             ("FAQ", f"{pre}index.html#faq", "faq")]
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == current else ""}>{t}</a>' for t, h, k in items)
    return f"""<header class="top">
  <div class="in">
    <a class="brand" href="{pre}index.html"><span class="logo" aria-hidden="true">&forall;</span><span>maths-edu-4all<small>Mathematics and computer programs</small></span></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">{nav}</nav>
  </div>
</header>
"""

def footer(pre):
    mods = "".join(f'<a href="{pre}{m["folder"]}/index.html">{m["name"]}</a>' for m in MODS)
    return f"""<footer class="foot">
  <div class="in">
    <div>
      <a class="brand" href="{pre}index.html"><span class="logo" aria-hidden="true">&forall;</span><span>maths-edu-4all</span></a>
      <p>Free notes with exercises and answers, and Mathematica notebooks for experimenting, for undergraduate and graduate students.</p>
      <p class="small">&copy; 2026 Nikolaos Marmaridis &middot; see <a href="https://github.com/nikosmarmar/maths-edu-4all/blob/main/LICENSE">licence</a></p>
    </div>
    <div><h4>Modules</h4>{mods}</div>
    <div><h4>Site</h4><a href="{pre}notebooks.html">How to use the notebooks</a><a href="{pre}index.html#faq">FAQ</a><a href="https://github.com/nikosmarmar/maths-edu-4all">Source on GitHub</a></div>
  </div>
</footer>
<script src="{pre}assets/site.js"></script>
</body>
</html>
"""

# ---------------------------------------------------------------- home page
def hero_figure():
    """Six small pictures, two per module; site.js shows two of them, from different modules, chosen at random."""
    rows = [("T","T","T","T"), ("T","F","F","F"), ("F","T","T","T"), ("F","F","T","T")]
    tr = "".join("<tr>" + "".join(f'<td class="{"t" if v == "T" else "f"}">{v}</td>' for v in r) + "</tr>" for r in rows)
    gx = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="190"/>' for x in range(0, 261, 40))
    gy = "".join(f'<line x1="0" y1="{y}" x2="260" y2="{y}"/>' for y in range(0, 191, 38))
    AR = '<defs><marker id="ar{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>'
    L = "linear_transformations_module"
    figs = []
    # Foundations 1: truth table
    figs.append(("F", f"""<figure class="hfig"><table class="tt"><caption><i>p</i> &rarr; <i>q</i> &equiv; &not;<i>q</i> &rarr; &not;<i>p</i></caption>
  <tr><th><i>p</i></th><th><i>q</i></th><th><i>p</i>&rarr;<i>q</i></th><th>&not;<i>q</i>&rarr;&not;<i>p</i></th></tr>{tr}</table>
  <figcaption>An implication and its contrapositive have the same truth table. <a href="{F}/index.html">Foundations</a></figcaption></figure>"""))
    # Foundations 2: Venn diagram, De Morgan
    figs.append(("F", f"""<figure class="hfig vec"><svg viewBox="0 0 280 190" role="img" aria-label="Two overlapping discs A and B in a rectangle; the region outside both discs is shaded">
  <rect x="6" y="6" width="268" height="178" rx="6" fill="#1f5c4a40" stroke="#1f5c4a66"/>
  <circle cx="110" cy="95" r="62" fill="#f8fbf9"/><circle cx="170" cy="95" r="62" fill="#f8fbf9"/>
  <circle cx="110" cy="95" r="62" fill="none" stroke="#1f5c4a" stroke-width="3"/><circle cx="170" cy="95" r="62" fill="none" stroke="#2c6fb0" stroke-width="3"/>
  <text x="70" y="100" class="lu">A</text><text x="196" y="100" class="lv">B</text><text x="16" y="176" class="lw" style="font-size:17px">(A &cup; B)&#7580; = A&#7580; &cap; B&#7580;</text></svg>
  <figcaption>De Morgan&rsquo;s law: the points outside A &cup; B are those outside A and outside B. <a href="{F}/index.html">Foundations</a></figcaption></figure>"""))
    # Vector Spaces 1: parallelogram
    figs.append(("V", f"""<figure class="hfig vec"><svg viewBox="-20 -20 300 230" role="img" aria-label="Two vectors u and v and their sum u + v, the diagonal of the parallelogram they span">
  {AR.format(k=1)}
  <g class="grid">{gx}{gy}</g><polygon class="par" points="0,190 160,152 240,38 80,76"/>
  <line class="u" x1="0" y1="190" x2="160" y2="152" marker-end="url(#ar1)"/><line class="v" x1="0" y1="190" x2="80" y2="76" marker-end="url(#ar1)"/>
  <line class="w" x1="0" y1="190" x2="240" y2="38" marker-end="url(#ar1)"/>
  <text x="150" y="178" class="lu">u</text><text x="38" y="118" class="lv">v</text><text x="192" y="40" class="lw">u + v</text></svg>
  <figcaption>The sum of two vectors is the diagonal of their parallelogram. <a href="{V}/index.html">Vector Spaces</a></figcaption></figure>"""))
    # Vector Spaces 2: the grid of a basis
    b1, b2, o = (60, -15), (25, -45), (30, 190)
    gl = "".join(f'<line x1="{o[0]+i*b1[0]-1*b2[0]}" y1="{o[1]+i*b1[1]-1*b2[1]}" x2="{o[0]+i*b1[0]+4*b2[0]}" y2="{o[1]+i*b1[1]+4*b2[1]}"/>' for i in range(-1, 5)) + \
         "".join(f'<line x1="{o[0]-1*b1[0]+j*b2[0]}" y1="{o[1]-1*b1[1]+j*b2[1]}" x2="{o[0]+4*b1[0]+j*b2[0]}" y2="{o[1]+4*b1[1]+j*b2[1]}"/>' for j in range(-1, 5))
    vx, vy = o[0]+2*b1[0]+b2[0], o[1]+2*b1[1]+b2[1]
    figs.append(("V", f"""<figure class="hfig vec"><svg viewBox="0 0 300 220" role="img" aria-label="The slanted grid of a basis b1, b2 and the vector v = 2 b1 + b2">
  {AR.format(k=2)}<g stroke="#bcd0c6" stroke-width="1.2">{gl}</g>
  <line class="u" x1="{o[0]}" y1="{o[1]}" x2="{o[0]+b1[0]}" y2="{o[1]+b1[1]}" marker-end="url(#ar2)"/><line class="v" x1="{o[0]}" y1="{o[1]}" x2="{o[0]+b2[0]}" y2="{o[1]+b2[1]}" marker-end="url(#ar2)"/>
  <line class="w" x1="{o[0]}" y1="{o[1]}" x2="{vx}" y2="{vy}" marker-end="url(#ar2)"/>
  <text x="{o[0]+b1[0]-6}" y="{o[1]+b1[1]+24}" class="lu">b&#8321;</text><text x="{o[0]+b2[0]-26}" y="{o[1]+b2[1]+4}" class="lv">b&#8322;</text><text x="{vx+8}" y="{vy+2}" class="lw">v</text></svg>
  <figcaption>A basis gives a grid of coordinates: here v = 2b&#8321; + b&#8322;, so v has coordinates (2, 1). <a href="{V}/index.html">Vector Spaces</a></figcaption></figure>"""))
    # Linear Transformations 1: a shear of the unit square
    figs.append(("L", f"""<figure class="hfig vec"><svg viewBox="-20 -20 320 220" role="img" aria-label="The unit square and its image under the shear T(x, y) = (x + y, y), a parallelogram">
  {AR.format(k=3)}<g class="grid">{gx}{gy}</g>
  <polygon points="40,170 120,170 120,90 40,90" fill="none" stroke="#1f5c4a66" stroke-dasharray="4 4" stroke-width="2"/>
  <polygon class="par" points="40,170 120,170 200,90 120,90"/>
  <line class="u" x1="40" y1="170" x2="120" y2="170" marker-end="url(#ar3)"/><line class="v" x1="40" y1="170" x2="40" y2="90" marker-end="url(#ar3)"/>
  <line class="w" x1="40" y1="170" x2="120" y2="90" marker-end="url(#ar3)"/>
  <text x="84" y="194" class="lu">e&#8321; = T(e&#8321;)</text><text x="2" y="80" class="lv">e&#8322;</text><text x="128" y="80" class="lw">T(e&#8322;)</text></svg>
  <figcaption>A linear map is determined by the images of a basis: the shear T(x, y) = (x + y, y) turns the unit square into a parallelogram. <a href="{L}/index.html">Linear Transformations</a></figcaption></figure>"""))
    # Linear Transformations 2: fibers as translates of the kernel
    lines = "".join(f'<line x1="{-20+c}" y1="200" x2="{140+c}" y2="-10" stroke="#2c6fb0" stroke-width="2" opacity=".55"/>' for c in (-120, -60, 60, 120, 180))
    figs.append(("L", f"""<figure class="hfig vec"><svg viewBox="-20 -20 300 230" role="img" aria-label="Parallel lines: the kernel of a linear map through the origin and its translates, the fibers">
  <g class="grid">{gx}{gy}</g>{lines}
  <line x1="-20" y1="200" x2="140" y2="-10" stroke="#9a5b1e" stroke-width="3.5"/><circle cx="60" cy="95" r="5" fill="#9a5b1e"/>
  <text x="70" y="110" class="lw" style="paint-order:stroke;stroke:#f8fbf9;stroke-width:6px;stroke-linejoin:round;font-size:16px">0</text><text x="110" y="45" class="lw" style="paint-order:stroke;stroke:#f8fbf9;stroke-width:6px;stroke-linejoin:round">ker T</text><text x="186" y="150" class="lv" style="paint-order:stroke;stroke:#f8fbf9;stroke-width:6px;stroke-linejoin:round;font-size:17px">p + ker T</text></svg>
  <figcaption>The fibers of a linear map are the translates p + ker T of its kernel, one over each point of the image. <a href="{L}/index.html">Linear Transformations</a></figcaption></figure>"""))
    html_ = []
    for i, (mod, f) in enumerate(figs):
        f = f.replace('<figure class="hfig', f'<figure data-mod="{mod}"' + (' hidden' if i not in (0, 2) else '') + ' class="hfig', 1)
        html_.append(f)
    return '<div class="fig" id="hero-figs">\n  ' + "\n  ".join(html_) + "\n</div>"

def home():
    nchap = sum(len(m["ch"]) for m in MODS); nnb = sum(m["nbs"] for m in MODS)
    mods = ""
    for m in MODS:
        toc = ""
        for n, f, t, d, nb in m["chapters"]:
            pdf = pdf_path(m, f)
            read = reader_url("", pdf, f"{m['name']}, Chapter {n}: {t}")
            links = [f'<a href="{read}">Read online</a>', f'<a href="{pdf}" download title="Download the PDF ({size(pdf)})">Download PDF</a>']
            if nb:
                links.append("<span class=\"nw\">Download notebooks</span> " + " ".join(
                    f'<a class="nbl" href="{m["folder"]}/{f}/{nbf}" download title="{E(nbf)}">{lab}</a>' for nbf, lab, dd in nb))
                if len(nb) > 1:
                    z = make_zip(m, n, f, nb)
                    links.append(f'<a href="{m["folder"]}/{f}/{z}" download title="All notebooks of Chapter {n} (.zip)">Download all (.zip)</a>')
            toc += (f'<li id="{m["key"]}-ch{n}"><b>{n}</b><span class="ct"><a class="cht" href="{read}">{E(t)}</a>'
                    f'<span class="cl">{" &middot; ".join(links)}</span></span></li>')
        mods += f"""<article class="mod">
  <div><p class="k">Module {m['num']}</p><h3><a href="{m['folder']}/index.html">{m['name']}</a></h3><p>{m['short']}</p>
  <p class="figs"><span><b>{len(m['ch'])}</b> chapters and an overview</span><span><b>{m['nbs']}</b> notebooks</span><span>Before: {m['before']}</span></p>
  <p class="hint2">Click a chapter title or <i>Read online</i> to read the chapter in the browser; <i>Download PDF</i> saves it on your computer, and the boxes after <i>Download notebooks</i> (such as 1a) save its Mathematica notebooks.</p></div>
  <ol class="mtoc">{toc}</ol>
</article>
"""
    steps = [("Choose a module", "A module is a short course on one topic, divided into chapters."),
             ("Read the chapter", "Definitions, theorems with proofs, worked examples and pictures, in one PDF."),
             ("Open its notebook", "Every chapter has Mathematica notebooks with sliders, pictures and tables to experiment with."),
             ("Observe, then explain", "Computer exercises ask you to observe on examples and then to prove what you observed."),
             ("Do the exercises", "Practice, proofs and challenges at the end of each chapter, in increasing difficulty."),
             ("Check your answers", "Answers and hints follow the exercises; try first, then compare.")]
    st = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in steps)
    aud = [("Undergraduate students", "A first, careful course in the language of mathematics and in linear algebra.",
            ["Every notion defined before it is used", "Graded exercises: practice, proofs, challenges", "Answers and hints for checking your work"]),
           ("Graduate students", "A compact reference to review foundations and to go further.",
            ["Complete proofs, precise statements", "Challenge problems beyond the standard course", "Notebooks for testing conjectures on examples"]),
           ("Teachers and self-learners", "Material that can be used in class or studied alone.",
            ["Each chapter is a separate PDF", "Pictures and interactive panels for lectures", "Free to read, print and share"])]
    au = "".join(f"<div><h3>{a}</h3><p>{b}</p><ul>{''.join(f'<li>{x}</li>' for x in c)}</ul></div>" for a, b, c in aud)
    faq = [("Is everything free?", "Yes. All notes and notebooks can be downloaded, printed and shared freely; see the <a href=\"https://github.com/nikosmarmar/maths-edu-4all/blob/main/LICENSE\">licence</a>."),
           ("What do I need to know before starting?", "For Foundations, school mathematics is enough. Vector Spaces assumes the language of Foundations (sets, functions, fields) and some familiarity with systems of linear equations. Linear Transformations assumes Vector Spaces."),
           ("Do I need Mathematica?", "To compute the notebooks, yes; many universities provide a campus licence. Without it you can read the notebooks with the free Wolfram Player, or compute them in the browser with a free Wolfram Cloud account. See <a href=\"notebooks.html\">How to use the notebooks</a>."),
           ("In which order should I read the modules?", "Start with Foundations unless you already know its material; the other modules refer to it for notation and basic facts."),
           ("Where are the solutions to the exercises?", "At the end of each chapter, after the exercises: numerical answers for practice exercises and hints or outlines for proofs and challenges."),
           ("I found a mistake. How can I report it?", "Please open an issue on the <a href=\"https://github.com/nikosmarmar/maths-edu-4all/issues\">GitHub page</a> of the project, with the chapter and page number.")]
    fq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    # sample chapters: every chapter of every module; site.js shows one of them at random
    samples = []
    for m in MODS:
        for n, f, t, d, nb in m["chapters"][1:]:
            pdf = pdf_path(m, f)
            if len(nb) > 1:
                nbh, nbl = f"{m['folder']}/{f}/notebooks_chapter_{n}.zip", "Its notebooks (.zip)"
            else:
                nbh, nbl = f"{m['folder']}/{f}/{nb[0][0]}", "Its notebook"
            samples.append(dict(k=f"A sample chapter &middot; {m['name']}, Chapter {n}", t=E(t), d=d,
                                read=reader_url("", pdf, f"{m['name']}, Chapter {n}: {t}").replace("&amp;", "&"),
                                nb=nbh, nbl=nbl, size=f"PDF &middot; {size(pdf)}", img=f"assets/img/sample/{m['key']}-{n}.jpg",
                                alt=E(f"A page of the chapter {t}")))
    s0 = samples[0]
    sjson = json.dumps(samples, ensure_ascii=False).replace("</", "<\\/")
    s = head("maths-edu-4all · Mathematics and computer programs",
             "Free notes in mathematics for undergraduate and graduate students, with exercises, answers and interactive Mathematica notebooks.", "")
    s += header("", "")
    s += f"""<main id="main">
<section class="hero"><div class="in">
  <div>
    <h1>Mathematics, explained and computed</h1>
    <p class="lead">Carefully written notes for undergraduate and graduate students, each chapter with worked examples, exercises and answers, together with Mathematica notebooks in which every definition and theorem can be explored.</p>
    <p class="cta"><a class="btn light" href="#modules">Browse the modules</a><a class="btn ghost" href="#sample">Read a sample chapter</a></p>
    <ul class="facts"><li><b>{len(MODS)}</b>modules</li><li><b>{nchap}</b>chapters</li><li><b>{nnb}</b>notebooks</li><li>Free PDFs, hosted openly on GitHub</li></ul>
  </div>
  {hero_figure()}
</div></section>

<section class="band" id="modules"><div class="in">
  <h2>Modules</h2>
  <p class="sub">Each module consists of chapters; every chapter is a separate PDF and comes with its own Mathematica notebooks.</p>
  {mods}
</div></section>

<section class="band tint" id="how"><div class="in">
  <h2>How it works</h2>
  <p class="sub">Theory first, then exploration: read a chapter, experiment with its notebook, and test your understanding with the exercises.</p>
  <ol class="steps">{st}</ol>
  <p class="more">New to the notebooks? <a href="notebooks.html">How to use the notebooks</a>: what you need, how to open and compute a notebook, and how to read the notebooks without Mathematica.</p>
</div></section>

<section class="band" id="audience"><div class="in">
  <h2>Who it is for</h2>
  <p class="sub">The modules start from first principles and go as far as the subject requires. Each chapter states what it assumes.</p>
  <div class="aud">{au}</div>
</div></section>

<section class="band deep" id="sample"><div class="in sample">
  <div>
    <p class="k" id="smp-k">{s0['k']}</p>
    <h2 id="smp-t">{s0['t']}</h2>
    <p id="smp-d">{s0['d']}</p>
    <p class="cta"><a class="btn light" id="smp-read" href="{s0['read'].replace('&', '&amp;')}">Read the chapter</a><a class="btn ghost" id="smp-nb" href="{s0['nb']}" download>{s0['nbl']}</a><span class="small" id="smp-size">{s0['size']}</span></p>
    <p class="small smp-more">A chapter chosen at random from all modules. <button type="button" class="btn ghost sm" id="smp-next" hidden>&#8635; Show another chapter</button></p>
  </div>
  <a class="page" id="smp-page" href="{s0['read'].replace('&', '&amp;')}"><img id="smp-img" src="{s0['img']}" alt="{s0['alt']}" loading="lazy" width="737" height="644"></a>
</div></section>
<script type="application/json" id="samples">{sjson}</script>

<section class="band" id="about"><div class="in about">
  <div><h2>About</h2><img class="author" src="assets/img/author.jpg" alt="Nikolaos Marmaridis" width="120" height="120">
  <p class="lead2">The notes and notebooks are written by Nikolaos Marmaridis. They are offered freely to students and teachers everywhere.</p></div>
  <div>
    <p>Nikolaos (Nikos) Marmaridis is Professor Emeritus of Mathematics at the University of Ioannina, Greece. He studied mathematics at Aristotle University of Thessaloniki and received his Ph.D. from the University of Zurich in 1978 under the supervision of Peter Gabriel. His research interests include representation theory, category theory, homological algebra, Galois theory, and profinite groups.</p>
    <p>He has taught undergraduate and postgraduate courses in algebra, linear algebra, number theory, and related subjects, and has supervised doctoral research. He is the author of <i>Group Theory</i> (in Greek) and <i>Basic Galois Theory</i> (Greek and English editions). He has also contributed to the editing and translation of university mathematics textbooks. Through his educational websites, he shares mathematical notes and computational resources for students and teachers.</p>
    <p>Corrections and suggestions are welcome through the <a href="https://github.com/nikosmarmar/maths-edu-4all/issues">issue page</a> of the project on GitHub.</p>
  </div>
</div></section>

<section class="band tint" id="faq"><div class="in">
  <h2>Frequently asked questions</h2>
  <div class="faq">{fq}</div>
</div></section>
</main>
"""
    return s + footer("")

# ---------------------------------------------------------------- module pages
def module_page(m):
    pre = "../"
    toc = "".join(f'<li><a href="#ch{n}"><b>{n}</b>{E(t)}</a></li>' for n, f, t, d, nb in m["chapters"])
    rows = ""
    for n, folder, title, topics, nbs in m["chapters"]:
        pdf = pdf_path(m, folder)
        read = reader_url(pre, pdf, f"{m['name']}, Chapter {n}: {title}")
        nbl = ""
        if nbs:
            items = "".join(
                f'<li><span class="nbn">{lab}</span><span><a href="{folder}/{nbf}" download>{E(nbf)}</a><small>{d}</small></span>'
                f'<span class="sz">{size(f"{m["folder"]}/{folder}/{nbf}")}</span></li>' for nbf, lab, d in nbs)
            zipl = ""
            if len(nbs) > 1:
                z = make_zip(m, n, folder, nbs)
                zipl = f'<a class="zip" href="{folder}/{z}" download>Download all {len(nbs)} notebooks of Chapter {n} (.zip, {size(f"{m["folder"]}/{folder}/{z}")})</a>'
            word = "notebook" if len(nbs) == 1 else "notebooks"
            nbl = f'<details class="nbs"><summary>{len(nbs)} Mathematica {word}</summary><ul>{items}</ul>{zipl}</details>'
        rows += f"""<article class="ch" id="ch{n}"><div class="num">{n}</div><div>
  <h2>{E(title)}</h2><p>{topics}</p>
  <p class="acts"><a class="btn" href="{read}">Read online</a><a class="btn line" href="{folder}/{folder}.pdf" download>Download PDF &middot; {size(pdf)}</a></p>
  {nbl}
</div></article>
"""
    s = head(f"{m['name']} · maths-edu-4all", m["lead"], pre)
    s += header(pre, "modules")
    s += f"""<main id="main">
<section class="mhero" id="overview"><div class="in">
  <p class="crumb"><a href="{pre}index.html">Home</a> / <a href="{pre}index.html#modules">Modules</a> / {m['name']}</p>
  <p class="k">Module {m['num']}</p>
  <h1>{m['name']}</h1>
  <p class="lead">{m['lead']}</p>
  <ul class="facts"><li><b>{len(m['ch'])}</b>chapters and an overview</li><li><b>{m['nbs']}</b>Mathematica notebooks</li><li>Exercises with answers and hints</li><li>Before: {m['before']}</li></ul>
</div></section>
<div class="in mgrid">
  <aside class="side" aria-label="Contents of the module"><p class="k">Contents</p><ol>{toc}</ol>
  <p class="hint">Read a chapter first, then experiment with its notebooks. New to the notebooks? <a href="{pre}notebooks.html">How to use the notebooks</a>.</p>
  <p class="hint"><a href="{pre}index.html#modules">&larr; All modules</a></p></aside>
  <div class="chs">{rows}</div>
</div>
</main>
"""
    return s + footer(pre)

# ---------------------------------------------------------------- notebooks guide
def guide():
    steps = [("What you need", "The notebooks are Mathematica files (<code>.nb</code>). Open them with Wolfram Mathematica on your computer; many universities provide a campus licence for their students."),
             ("Download and open", "Click the name of a notebook on a module page and open the downloaded file in Mathematica."),
             ("Compute the notebook", "The notebooks are stored without results, so at first you see only text and code. Choose <b>Evaluation &gt; Evaluate Notebook</b>, or click into an input cell and press <b>Shift+Enter</b>. If a section needs an earlier one, its first line says so (for example, &ldquo;evaluate Section 1 first&rdquo;)."),
             ("Experiment", "Each section starts with <i>What we do</i> and <i>What to observe</i>. Move the sliders, click the buttons and drag the points in the pictures, and watch how the tables under the pictures change."),
             ("Computer exercises", "The exercises marked M<i>s</i>.<i>k</i> (M for Mathematica) follow the example they belong to. They ask you to experiment, to observe, and then to explain the observation mathematically. Remember: a computation can suggest a theorem or refute a claim, but it does not prove a statement about infinitely many objects."),
             ("Change the code", "All code uses ordinary built-in Mathematica functions. Change an input, evaluate again and compare. If something behaves strangely, choose <b>Evaluation &gt; Quit Kernel</b> and evaluate the notebook again from the top.")]
    st = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in steps)
    mods = " &middot; ".join(f'<a href="{m["folder"]}/index.html">{m["name"]}</a>' for m in MODS)
    s = head("How to use the notebooks · maths-edu-4all", "How to open, compute and explore the Mathematica notebooks of maths-edu-4all, and how to read them without Mathematica.", "")
    s += header("", "guide")
    s += f"""<main id="main">
<section class="mhero"><div class="in">
  <p class="crumb"><a href="index.html">Home</a> / How to use the notebooks</p>
  <h1>How to use the notebooks</h1>
  <p class="lead">Each chapter has Mathematica notebooks with the same number. Read the chapter first, then use the notebooks to experiment with its examples.</p>
</div></section>
<section class="band"><div class="in"><ol class="rail">{st}</ol></div></section>
<section class="band tint"><div class="in">
  <h2>Without Mathematica</h2><p class="sub">There are two free ways.</p>
  <div class="two">
    <div><h3>Wolfram Player</h3><p class="k">Reading only</p><p>Download the free <a href="https://www.wolfram.com/player/">Wolfram Player</a> for macOS, Windows, Linux or iOS and install it. Then open a downloaded notebook with it (double-click the file, or use <b>File &gt; Open</b> in Player). You can read all the explanations and the code. Player cannot compute the notebooks, however, so the pictures, tables and interactive panels do not appear.</p></div>
    <div><h3>Wolfram Cloud</h3><p class="k">Computing in the browser</p><p>For personal study you can open a free <a href="https://www.wolframcloud.com">Wolfram Cloud</a> Basic account, upload a notebook and evaluate it in your web browser; then the pictures and panels appear. The free plan has limits: files expire after 60 days and computing time per month is limited.</p></div>
  </div>
  <p class="more">To the modules: {mods}</p>
</div></section>
</main>
"""
    return s + footer("")

# ---------------------------------------------------------------- reader
def reader():
    chapters = {}
    for m in MODS:
        lst = [{"file": pdf_path(m, f), "title": f"{m['name']}, Chapter {n}: {t}", "short": f"Chapter {n}: {t}"} for n, f, t, d, nb in m["chapters"]]
        chapters[m["folder"]] = {"name": m["name"], "key": m["key"], "list": lst}
    data = json.dumps(chapters).replace("</", "<\\/")
    s = head("Reading · maths-edu-4all", "Read the notes of maths-edu-4all in the browser.", "")
    s += header("", "modules")
    s += """<main id="main" class="reader">
<div class="bar">
  <a class="back" id="back" href="index.html#modules">&larr; Contents</a>
  <div class="ttl"><small id="doc-mod"></small><span id="doc-title">Notes</span></div>
  <div class="ctl"><a class="btn line sm" id="prev" href="#" hidden>&larr; Previous</a><a class="btn line sm" id="next" href="#" hidden>Next &rarr;</a><a class="btn light sm" id="dl" href="#" download>Download PDF</a></div>
</div>
<iframe id="viewer" title="PDF reader" src="about:blank"></iframe>
<noscript><p class="in">This page needs JavaScript. You can download the notes from the module pages instead.</p></noscript>
</main>
<script>
(function () {
  var C = """ + data + """;
  var q = new URLSearchParams(location.search);
  var file = q.get('file') || '';
  var ok = /^[A-Za-z0-9_\\-\\/]+\\.pdf$/.test(file) && file.indexOf('..') < 0;
  var title = q.get('title') || 'Notes';
  var t = document.getElementById('doc-title');
  if (!ok) { t.textContent = 'File not found'; return; }
  var mod = file.split('/')[0], M = C[mod];
  var parts = title.split(': ');
  t.textContent = parts.length > 1 ? parts.slice(1).join(': ') : title;
  document.getElementById('doc-mod').textContent = parts.length > 1 ? parts[0] : '';
  document.title = title + ' \\u00b7 maths-edu-4all';
  document.getElementById('dl').setAttribute('href', file);
  var back = document.getElementById('back');
  var from = 'home';
  try {
    var r = document.referrer || '';
    if (r.indexOf(location.origin) === 0 && r.indexOf('/read.html') < 0) { from = r.indexOf('/' + mod + '/') >= 0 ? 'module' : 'home'; sessionStorage.setItem('readerFrom', from); }
    else { from = sessionStorage.getItem('readerFrom') || 'home'; }
  } catch (e) {}
  if (M) {
    var i = M.list.findIndex(function (c) { return c.file === file; });
    if (from === 'module') { back.setAttribute('href', mod + '/index.html' + (i >= 0 ? '#ch' + i : '')); back.textContent = '\\u2190 ' + M.name; }
    else { back.setAttribute('href', 'index.html#' + (i >= 0 ? M.key + '-ch' + i : 'modules')); back.textContent = '\\u2190 Contents'; }
    function link(id, c) { var a = document.getElementById(id); a.href = 'read.html?file=' + encodeURIComponent(c.file) + '&title=' + encodeURIComponent(c.title); a.title = c.short; a.hidden = false; }
    if (i > 0) link('prev', M.list[i - 1]);
    if (i >= 0 && i < M.list.length - 1) link('next', M.list[i + 1]);
  }
  var vurl = 'assets/pdfjs/web/viewer.html?file=' + encodeURIComponent('../../../' + file) + '#zoom=auto&pagemode=none';
  var vw = document.getElementById('viewer');
  try { vw.contentWindow.location.replace(vurl); } catch (e) { vw.src = vurl; }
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

out = {"index.html": home(), "notebooks.html": guide(), "read.html": reader(),
       **{f"{m['folder']}/index.html": module_page(m) for m in MODS},
       f"{F}/programs/index.html": redirect("../index.html"), f"{V}/programs/index.html": redirect("../index.html")}
for p, t in out.items():
    open(os.path.join(R, p), "w").write(t)
    print("wrote", p, len(t))
