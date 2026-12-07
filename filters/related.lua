-- Turns ::: {.related label="Also in the 1860s"} into a collapsible <details> panel.
-- Closed by default; add open="true" to start it expanded.
-- Also turns ::: {.tidbit collapse="true" label="Trivia"} into a collapsed tidbit.
local function esc(s)
  return (s:gsub('&', '&amp;'):gsub('<', '&lt;'):gsub('>', '&gt;'):gsub('"', '&quot;'))
end

local function details(el, class, label, bodyclass)
  local open = el.attributes.open and ' open' or ''
  local out = { pandoc.RawBlock('html',
    '<details class="' .. class .. '"' .. open .. '><summary>' .. esc(label) ..
    '</summary><div class="' .. bodyclass .. '">') }
  for _, b in ipairs(el.content) do table.insert(out, b) end
  table.insert(out, pandoc.RawBlock('html', '</div></details>'))
  return out
end

function Div(el)
  if not FORMAT:match('html') then return nil end
  if el.classes:includes('related') then
    return details(el, 'related', el.attributes.label or 'Related', 'related-body')
  end
  if el.classes:includes('tidbit') and el.attributes.collapse then
    return details(el, 'tidbit tidbit-collapse', el.attributes.label or 'Trivia', 'tidbit-body')
  end
  return nil
end
