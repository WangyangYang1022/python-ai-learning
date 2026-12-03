m_list=["a.pdf","b.pdf","c.pdf","d.pdf"]

ma_list=["AA.PDF","BB.PDF","CC.PDF","DD.PDF"]

print(m_list)

print(len(m_list))

print(m_list[0])

m_list[2]="CC.PDF"

print(m_list)

m_list.append('e.pdf')

print(m_list)

m_list.extend(ma_list)
print(m_list)