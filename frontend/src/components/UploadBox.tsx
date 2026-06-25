import { useDropzone } from "react-dropzone";

export default function UploadBox() {
    const { getRootProps, getInputProps } = useDropzone();

    return (
        <div {...getRootProps()}>
            <input {...getInputProps()} />
            Drop file here
        </div>
    )
}