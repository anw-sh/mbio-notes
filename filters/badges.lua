-- badges.lua: organism and section badges for microBiology Notes.
--   Organism: [Staphylococcus aureus]{.org tags="gp,bsl2"}
--             [E. coli]{.org tags="gn" name="Escherichia coli"}   (name = index entry)
--   Section:  ## Gram staining {#sec-gram .exam}     (or .beyond)
-- Tags are defined in badges.json; each badge links to its entry in organisms.qmd.

local cfg

local function config()
  if not cfg then
    local f = assert(io.open(quarto.project.directory .. "/badges.json", "r"))
    cfg = quarto.json.decode(f:read("a"))
    f:close()
  end
  return cfg
end

local function index_href(key)
  local offset = quarto.project.offset or "."
  return offset .. "/organisms.html#tag-" .. key
end

-- "anv:<name>" = custom icon from badges.css; anything else = Bootstrap Icons name
local function icon_class(icon)
  local custom = icon:match("^anv:(.+)$")
  return custom and ("mb-i mb-i-" .. custom) or ("bi bi-" .. icon)
end

-- Groups shown as icon only (name in the tooltip and aria-label).
-- Override with "icon_only_groups": [...] in badges.json.
local function icon_only(group)
  local groups = config().icon_only_groups or { "shape", "stain" }
  for _, g in ipairs(groups) do
    if g == group then return true end
  end
  return false
end

local function badge(key, def, kind)
  if quarto.doc.is_format("html") then
    if kind == "org" and icon_only(def.group) then
      return pandoc.RawInline("html", string.format(
        '<a class="mb-badge mb-icon-only mb-%s mb-g-%s b-%s" href="%s" title="%s" aria-label="%s"><i class="%s" aria-hidden="true"></i></a>',
        kind, def.group or kind, key, index_href(key), def.name, def.name, icon_class(def.icon)))
    end
    return pandoc.RawInline("html", string.format(
      '<a class="mb-badge mb-%s mb-g-%s b-%s" href="%s" title="%s"><i class="%s" aria-hidden="true"></i>%s</a>',
      kind, def.group or kind, key, index_href(key), def.name, icon_class(def.icon), def.label))
  end
  return pandoc.Str(def.label)   -- PDF and other formats: plain text
end

-- Section badges go inside the heading, so Pandoc also copies them into the
-- table of contents. A raw <a> there becomes a TOC link that Quarto's scroll
-- tracker can't parse, which freezes the TOC highlight. Building the badge as a
-- real pandoc.Link inside a wrapper span lets Pandoc strip the link from the TOC
-- copy; badges.css then hides the leftover wrapper there.
local function sec_badge(key, def)
  if not quarto.doc.is_format("html") then return pandoc.Str(def.label) end
  local icon = pandoc.RawInline("html", string.format(
    '<i class="%s" aria-hidden="true"></i>', icon_class(def.icon)))
  local link = pandoc.Link({ icon, pandoc.Str(def.label) }, index_href(key), def.name,
    { class = "mb-badge mb-sec mb-g-" .. (def.group or "sec") .. " b-" .. key })
  return pandoc.Span({ link }, { class = "mb-sec-wrap" })
end

function Span(el)
  if not el.classes:includes("org") then return nil end
  local defs = config().organism
  -- Stain first, then shape ("Gram-negative, rod"), then the rest in the order written.
  local rank = { wall = 1, shape = 2 }
  local keys = pandoc.List()
  for key in (el.attributes.tags or ""):gmatch("[^,%s]+") do
    if defs[key] then
      keys:insert(key)
    else
      quarto.log.warning("badges.lua: unknown organism tag '" .. key .. "'")
    end
  end
  local pos = {}
  for i, k in ipairs(keys) do pos[k] = i end
  table.sort(keys, function(a, b)
    local ra, rb = rank[defs[a].group] or 3, rank[defs[b].group] or 3
    if ra ~= rb then return ra < rb end
    return pos[a] < pos[b]
  end)
  local badges = pandoc.List()
  for _, key in ipairs(keys) do
    badges:insert(badge(key, defs[key], "org"))
  end
  local out = pandoc.List({ pandoc.Emph(el.content) })
  if quarto.doc.is_format("html") then
    out:extend(badges)
  elseif #badges > 0 then
    local txt = pandoc.List({ pandoc.Space(), pandoc.Str("(") })
    for i, b in ipairs(badges) do
      if i > 1 then txt:insert(pandoc.Str(", ")) end
      txt:insert(b)
    end
    txt:insert(pandoc.Str(")"))
    out:extend(txt)
  end
  return pandoc.Span(out, { class = "org" })
end

function Header(el)
  local defs = config().section
  for key, def in pairs(defs) do
    if el.classes:includes(key) then
      el.content:insert(pandoc.Space())
      el.content:insert(sec_badge(key, def))
    end
  end
  return el
end
