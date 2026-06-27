import { useState } from "react";

import FileDropzone from "../components/FileDropzone";
import DownloadCard from "../components/DownloadCard";
import { batchConvert } from "../api/converterApi";
import ServiceGrid from "../components/ServiceGrid";
import { conversions } from "../constants/conversions";

export default function ConvertPage() {
  const [files, setFiles] = useState<File[]>([]);
  const [downloadUrl, setDownloadUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const availableConversions =
  files.length > 0
    ? conversions[
        files[0].name
          .split(".")
          .pop()
          ?.toLowerCase() || ""
      ] || []
    : [];

  const allSameType =
    files.length === 0 ||
      files.every(file =>
          file.name.split(".").pop()?.toLowerCase() ===
          files[0].name.split(".").pop()?.toLowerCase()
      );
    
  const sourceFormat =
    files.length > 0
        ? files[0].name
              .split(".")
              .pop()
              ?.toLowerCase() ?? ""
        : "";

  return (
    <div className="page">

      <h1>
        File Converter
      </h1>

      <FileDropzone
        files={files}
        setFiles={setFiles}
      />

      <ServiceGrid
          services={availableConversions}
          sourceFormat={sourceFormat}
          onSelect={async target => {
            if (files.length === 0) {
                return;
            }

            setLoading(true);
            setError("");

            try {
                const result =
                    await batchConvert(
                        files,
                        target
                    );

                setDownloadUrl(
                    result.download_url
                );
            } catch {
                setError(
                    "Conversion failed."
                );
            } finally {
                setLoading(false);
            }
          }}
      />

      {downloadUrl && (
        <DownloadCard
          downloadUrl={
            downloadUrl
          }
        />
      )}

      {files.length === 0 && (
        <p>Upload a file and choose a service.</p>
      )}

      {!allSameType && (
          <p>All uploaded files must be the same type.</p>
      )}

      {error && (
        <p>{error}</p>
      )}

    </div>
  );
}