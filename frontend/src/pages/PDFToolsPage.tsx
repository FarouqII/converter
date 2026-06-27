import { useState } from "react";
import FileDropzone from "../components/FileDropzone";
import ServiceGrid from "../components/ServiceGrid";
import { pdfTools } from "../constants/conversions";
import { compressPDF, extractPages, mergePDFs, splitPDF } from "../api/converterApi";
import DownloadCard from "../components/DownloadCard";

export default function PdfToolsPage() {
    const [files, setFiles] = useState<File[]>([]);
    const [downloadUrl, setDownloadUrl] = useState<string>("");
    const [loading, setLoading] = useState<boolean>(false);
    const [error, setError] = useState<string>("");

    async function handlePDFTools(
        action: string
    ) {
        if (action === "merge" && files.length < 2) {
            setError("Please upload at least two PDF files to merge.");
            return;
        }

        if (
            (action === "split" ||
            action === "compress" ||
            action === "extract") && files.length !== 1
        ) {
            setError("Please upload exactly one PDF file.");
            return;
        }

        setLoading(true);
        setError("");

        try {
            let result;
            switch(action) {
                case "merge":
                    result = await mergePDFs(files);
                    break;
                
                case "split":
                    result = await splitPDF(files[0]);
                    break;

                case "compress":
                    result = await compressPDF(files[0]);
                    break;
                
                case "extract":
                    result = await extractPages(files[0]);
                    break;
            }

            if (result) setDownloadUrl(result.download_url);
        } catch {
            setError("Operation Failed.");
        } finally { setLoading(false); }
    }
    return (

        <div className="page">

            <h1>
                PDF Tools
            </h1>

            <FileDropzone
                files={files}
                setFiles={setFiles}
            />

            {files.length > 0 && (
                <ServiceGrid 
                    services={pdfTools}
                    sourceFormat={"pdf"}
                    onSelect={handlePDFTools}
                />
            )}

            {loading && (
                <p>Processing...</p>
            )}

            {files.length === 0 && (
                <p>Upload a PDF file.</p>
            )}

            {error && (
                <p>{error}</p>
            )}

            {downloadUrl && (
                <DownloadCard 
                    downloadUrl={downloadUrl}
                />
            )}

        </div>

    );

}