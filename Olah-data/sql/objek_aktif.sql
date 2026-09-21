-- Active: 1762317602155@@172.17.5.20@1521
-- tidak ada dublikasi NIK, tetapi bisa jadi ada dublikas NOP karena satu orang bisa memiliki lebih dari satu objek pajak bumi.
SELECT *
FROM (
        SELECT
            pop.KD_PROPINSI || '.' || pop.KD_DATI2 || '.' || pop.KD_KECAMATAN || '.' || pop.KD_KELURAHAN || '.' || pop.KD_BLOK || '.' || pop.NO_URUT || '.' || pop.KD_JNS_OP AS NOP, pop.JNS_BUMI AS jns, pop.LUAS_BUMI AS luas, dop.SUBJEK_PAJAK_ID AS NIK, (
                SELECT dsp.NM_WP
                FROM IPROTAXPBB.DAT_SUBJEK_PAJAK dsp
                WHERE
                    dsp.SUBJEK_PAJAK_ID = dop.SUBJEK_PAJAK_ID
            ) AS SUBJEK, ROW_NUMBER() OVER (
                PARTITION BY
                    dop.SUBJEK_PAJAK_ID
                ORDER BY pop.NO_URUT
            ) rn
        FROM IPROTAXPBB.DAT_OP_BUMI pop
            INNER JOIN IPROTAXPBB.DAT_OBJEK_PAJAK dop ON (
                dop.KD_PROPINSI = pop.KD_PROPINSI
                AND dop.KD_DATI2 = pop.KD_DATI2
                AND dop.KD_KECAMATAN = pop.KD_KECAMATAN
                AND dop.KD_KELURAHAN = pop.KD_KELURAHAN
                AND dop.KD_BLOK = pop.KD_BLOK
                AND dop.NO_URUT = pop.NO_URUT
                AND dop.KD_JNS_OP = pop.KD_JNS_OP
            )
        WHERE
            pop.JNS_BUMI IN (1, 2, 3)
    )
WHERE
    rn = 1;

jika tidak ada kondisi NIK dan boleh NIK memiliki objek pajak bumi lebih dari satu, maka querynya akan seperti ini:
-- tidak ada dublikasi NIK, tetapi bisa jadi ada dublikas NOP karena satu orang bisa memiliki lebih dari satu objek pajak bumi.

SELECT
    pop.KD_PROPINSI || '.' || pop.KD_DATI2 || '.' || pop.KD_KECAMATAN || '.' || pop.KD_KELURAHAN || '.' || pop.KD_BLOK || '.' || pop.NO_URUT || '.' || pop.KD_JNS_OP AS NOP,
    pop.JNS_BUMI AS jns,
    pop.LUAS_BUMI AS luas,
    dop.SUBJEK_PAJAK_ID AS NIK,
    (
        SELECT dsp.NM_WP
        FROM IPROTAXPBB.DAT_SUBJEK_PAJAK dsp
        WHERE
            dsp.SUBJEK_PAJAK_ID = dop.SUBJEK_PAJAK_ID
    ) AS SUBJEK,
    ROW_NUMBER() OVER (
        PARTITION BY
            dop.SUBJEK_PAJAK_ID
        ORDER BY pop.NO_URUT
    ) rn
FROM IPROTAXPBB.DAT_OP_BUMI pop
    INNER JOIN IPROTAXPBB.DAT_OBJEK_PAJAK dop ON (
        dop.KD_PROPINSI = pop.KD_PROPINSI
        AND dop.KD_DATI2 = pop.KD_DATI2
        AND dop.KD_KECAMATAN = pop.KD_KECAMATAN
        AND dop.KD_KELURAHAN = pop.KD_KELURAHAN
        AND dop.KD_BLOK = pop.KD_BLOK
        AND dop.NO_URUT = pop.NO_URUT
        AND dop.KD_JNS_OP = pop.KD_JNS_OP
    )
WHERE
    pop.JNS_BUMI IN (1, 2, 3)