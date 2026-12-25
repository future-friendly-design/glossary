# 0027. Each page says what it is and how it connects, so the glossary can be read as a graph

**Status:** Accepted (field names proposed)
**Last updated:** 2026-12-25

### What we learned:
We are working towards a knowledge graph: a map where every page is a point and every link between pages says what kind of connection it is.
The glossary is its center, and guides, articles, learning resources and tools in other repositories connect to it.
Sam decided on 2026-12-25 to work towards this, and to add the information in clusters of related pages as they are written and reviewed, so nobody has to go back over every page at once.

Today `related` says that two terms connect, but not how.
A graph needs each connection to have one kind and a direction, so the frontmatter needs a few more fields.
Claude proposed these:

| Field | Goes on | What it says | Why it is worth adding |
| --- | --- | --- | --- |
| `content_type` | Every page | Term, guide, article, resource or tool | Pages from different repositories can be told apart |
| `child_of` | Terms | The one term it is nested under | It gives the graph its hierarchy, with the meaning set in [0010](0010-term-relationships-is-a-tree-vs-faceted-groupings.md) |
| `contrasts_with` | Terms | A term it is easily confused with, but is different from | Telling two terms apart is often what a reader came for |
| `covers` | Guides, articles, resources and tools | The glossary terms it teaches or uses | It ties everything else back to the glossary |

`slug`, `tags` and `related` stay as they are, and every repository that joins the graph uses the same names for them.

Three alternatives were rejected.
Putting everything in one repository would give one set of files, but the glossary has its own license, contributors and review rules, and links work across repositories without it.
Keeping only `related` costs nothing, but a map of it shows that things connect and never why.
Adding the fields to every page in one pass would be thorough, but it is a large job that would be put off, and new pages would be written without them in the meantime.

### Why it matters:
A reader, or an AI tool answering for one, can ask questions the pages cannot answer one at a time, such as what to learn first, or which terms have no guide yet.
It also shows the glossary as one system, where a change to one term can be traced to the others it affects.

### Implementation notes:
- Work one cluster at a time, starting with token naming, and look at the resulting map before starting the next cluster.
- A page can be published without these fields.
  They add to a page and never hold it back.
- The values are slugs, in the same form as `related`.
  `child_of` holds one slug, and the others can hold several.
- `child_of` is left out on a term at the top of its section.
- `contrasts_with` goes both ways, like the links in [0018](0018-links-between-entries-go-both-ways.md), and both terms also stay in `related`.
- `covers` goes one way. The reverse, which pages cover a term, is worked out by a script.
- Do not type anything a script can work out, such as page addresses or the reverse of a link.
- Four pages already have `entry_type` (`overview` or `pointer`), which says what kind of glossary page it is.
  That is a different question, which is why the new field has another name.
- Many terms had a parent chosen in the parked tracker ([0023](0023-the-airtable-tracker-is-frozen.md)).
  Use those as a starting point and check each one against the page as it is today.

Nothing checks these fields yet.
`scripts/check_glossary.py` would need to fail when a value has no entry, when a term has more than one parent, when a chain of parents loops back on itself, and when `contrasts_with` goes only one way.
That check comes with the first cluster.

### Documented in:
This record, until the first cluster adds the fields to `CONTRIBUTING.md` and the check.
