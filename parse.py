import quopri
import html
from string_manip import extract_between

filename = 'emails/swelist1110.eml'
with open(filename) as infile:
    raw = infile.read()
    eml_decoded = quopri.decodestring(raw).decode("utf-8", errors="ignore")
    contents = html.unescape(eml_decoded)

html_start = contents.find('<!DOCTYPE')

tag = '<p class="internship">'
tag_end = '</p>'
remaining = contents[contents.find(tag, html_start):]

with open(filename + '.csv', 'w', encoding='utf-8') as outfile:
    while tag in remaining:
        s_after_date = '<strong>'
        date_raw = extract_between(remaining, tag, s_after_date)
        date = date_raw.replace(' - ', '')

        s_before_firm = '<strong>'
        s_after_firm = '</strong>'
        firm_raw = extract_between(remaining, s_before_firm, s_after_firm)
        firm = firm_raw.replace(':', '')

        s_before_link = '<a href="'
        s_after_link = '?utm_source'
        link = extract_between(remaining, s_before_link, s_after_link)
        if len(link) > 100: # no utm_source
            link = extract_between(remaining, s_before_link, '">')

        s_before_role = '=swelist">'
        s_after_role = '</a>'
        role_raw = extract_between(remaining, s_before_role, s_after_role)
        role = role_raw.replace(' - ', '')

        outfile.write('\t'.join([firm, role, link, date]) + '\n')
        remaining = remaining[remaining.find(tag_end)+len(tag_end):]