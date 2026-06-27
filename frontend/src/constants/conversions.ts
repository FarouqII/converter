export interface Conversion {
    label: string;
    target: string;
}

export const conversions: Record<
    string,
    Conversion[]
> = {

    jpg: [
        {
            label: "JPG → PNG",
            target: "png"
        },
        {
            label: "JPG → WEBP",
            target: "webp"
        },
        {
            label: "JPG → AVIF",
            target: "avif"
        }
    ],

    webp: [
        {
            label: "WEBP → PNG",
            target: "png"
        },
        {
            label: "WEBP → JPG",
            target: "jpg"
        },
        {
            label: "WEBP → AVIF",
            target: "avif"
        }
    ],

    png: [
        {
            label: "PNG → JPG",
            target: "jpg"
        },
        {
            label: "PNG → WEBP",
            target: "webp"
        },
        {
            label: "PNG → AVIF",
            target: "avif"
        }
    ],

    pdf: [
        {
            label: "PDF → PNG",
            target: "png"
        },
        {
            label: "PDF → JPG",
            target: "jpg"
        }
    ],

    docx: [
        {
            label: "DOCX → PDF",
            target: "pdf"
        }
    ],

    pptx: [
        {
            label: "PPTX → PDF",
            target: "pdf"
        }
    ],

    xlsx: [
        {
            label: "XLSX → PDF",
            target: "pdf"
        }
    ]
};

export const pdfTools = [

    {
        label: "Merge PDFs",
        target: "merge"
    },

    {
        label: "Split PDF",
        target: "split"
    },

    {
        label: "Compress PDF",
        target: "compress"
    },

    {
        label: "Extract Pages",
        target: "extract"
    }

];