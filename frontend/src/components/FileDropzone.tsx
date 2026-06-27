import {
  useDropzone
} from "react-dropzone";

type Props = {
    files: File[];
    setFiles: (
        files: File[]
    ) => void;
};

export default function FileDropzone({
  files,
  setFiles,
}: Props) {

  const {
    getRootProps,
    getInputProps,
  } = useDropzone({

    multiple: true,

    onDrop: (
      acceptedFiles
    ) => {

      if (
        acceptedFiles.length
      ) {

        setFiles([
            ...files,
            ...acceptedFiles
        ]);

      }

    }

  });

  return (

    <div
      {...getRootProps()}
      className="filedropzone"
    >

      <input
        {...getInputProps()}
      />

      {files.length === 0 ? (
        <p>Drag files or click here</p>
      ) : (
        <div
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(auto-fill, minmax(140px, 1fr))",
            gap: 15,
            marginTop: 20,
            width: '100%',
          }}
        >
          {files.map((file, index) => {
            const extension =
              file.name
                .split(".")
                .pop()
                ?.toUpperCase();

              return (
                <div
                  className={`file-tile ${extension?.toLowerCase()}`} 
                  key={file.name}
                >
                  <div>
                    <span><b>{extension}</b></span>
                    <span style={{fontSize: 12}}>{file.name}</span>
                  </div>
                  <button
                    style={{cursor: "pointer"}}
                    onClick={e => {
                      e.stopPropagation();
                      setFiles(
                        files.filter((_, i) => i !== index)
                      )
                    }}
                    
                  >Remove File</button>
                </div>
              )
          })}
        </div>
      )}

    </div>

  );
}